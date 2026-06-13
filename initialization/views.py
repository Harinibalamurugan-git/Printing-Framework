from django.shortcuts import render, redirect
from django.contrib import messages
from ad_min.models import inkbit, printing
from django.core.mail import send_mail

# -------------------------------
# HOME
# -------------------------------
def initialization_home(request):
    return render(request, "initialization/initialization_home.html")

# -------------------------------
# REGISTER / LOGIN
# -------------------------------
def initialization_register(request):
    if request.method == 'POST':
        name = request.POST.get('username')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        department = request.POST.get('department')
        print(f"Name: {name}, Email: {email}, Phone: {phone}, Department: {department}")
        inkbit(name=name, email=email, phone=phone, department=department).save()
        messages.success(request, 'initialization Registration Successful, Kindly get the approval from admin for login credentials.')
        return redirect('/')
    return render(request, 'initialization/reg_log.html')

def initialization_login(request):
    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password']
        try:
            user = inkbit.objects.get(email=email, password=password)
            if user:
                user.login = True
                user.save()

                printing_data = printing.objects.filter().first()
                if printing_data:
                    project_id = printing_data.project_id
                    messages.info(request, f"{project_id} :: initialization Login Successful")
                    return redirect("/initialization_home/")
                else:
                    messages.info(request, "No printing data found.") 
                    return redirect("/initialization_register/")
            else:
                messages.info(request, "Wrong Credentials")
                return render(request, 'initialization/reg_log.html')
        except inkbit.DoesNotExist:
            messages.info(request, "Wrong Credentials")
            return render(request, 'initialization/reg_log.html')
    return render(request, 'initialization/reg_log.html')

# -------------------------------
# LOGOUT
# -------------------------------
def initialization_logout(request):
    messages.info(request, 'initialization Logout successful')
    return redirect('/')


import base64
import datetime
import json
import ast
from cryptography.fernet import Fernet
from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail


class Blockchain:
    def __init__(self):
        self.logs = []
    def log_operation(self, label, encrypted_value):
        self.logs.append({'timestamp': str(datetime.datetime.now()),
                          'label': label, 'encrypted_value': encrypted_value})
    def get_feedback(self):
        return f"Total encrypted fields processed: {len(self.logs)}"


def normalize_key(maybe_key):
    """
    Normalize input into a Fernet-compatible key (URL-safe base64-encoded 32-byte key).
    - If maybe_key is already a valid Fernet key (base64 urlsafe), return it as bytes.
    - Otherwise derive a deterministic key from the provided value by padding/truncating to 32 bytes
      and then base64-url-safe encoding it.
    """
    if not maybe_key:
        raise ValueError("No key provided")

    # If bytes, try to decode to str for validation
    if isinstance(maybe_key, (bytes, bytearray)):
        kstr = maybe_key.decode('utf-8', errors='ignore')
    else:
        kstr = str(maybe_key)

    kstr = kstr.strip()

    # If kstr already looks like a Fernet key (base64 urlsafe), validate it
    try:
        decoded = base64.urlsafe_b64decode(kstr)
        # valid Fernet key decodes to 32 bytes
        if len(decoded) == 32:
            return kstr.encode('utf-8')
    except Exception:
        pass

    # Otherwise derive a key: take raw bytes, pad/truncate to 32, then urlsafe_b64encode
    raw = kstr.encode('utf-8')
    raw32 = raw.ljust(32, b'0')[:32]
    key = base64.urlsafe_b64encode(raw32)
    return key


def encrypt_data(plain_text, key_bytes):
    """
    Encrypt using Fernet. key_bytes should be a Fernet key (bytes or value that normalize_key accepts).
    Returns the token as a utf-8 string.
    """
    key = normalize_key(key_bytes)
    f = Fernet(key)
    token = f.encrypt(plain_text.encode('utf-8'))
    return token.decode('utf-8')


def decrypt_data(encrypted_text, key_bytes):
    """
    Decrypt a Fernet token (utf-8 string) using key_bytes (or a value accepted by normalize_key).
    Returns the plaintext string.
    """
    if not encrypted_text:
        raise ValueError("No encrypted data provided")

    key = normalize_key(key_bytes)
    f = Fernet(key)
    try:
        plain = f.decrypt(encrypted_text.encode('utf-8'))
    except Exception as e:
        # keep error message similar to previous behavior
        raise ValueError(f"Decryption failed (wrong key or corrupted): {e}")
    return plain.decode('utf-8')


def ad_min_final_report(request):
    data = printing.objects.all()
    chain = Blockchain()

    if not data.exists():
        return render(request, 'initialization/ad_min_final_report.html', {'data': data})

    if data[0].initialization_decryption_key and data[0].initialization_decryption_key.strip():
        encoded_key = data[0].initialization_decryption_key
        key_bytes = normalize_key(encoded_key)
    else:
        encoded_key = Fernet.generate_key().decode('utf-8')
        key_bytes = normalize_key(encoded_key)
        data[0].initialization_decryption_key = encoded_key
        data[0].save()

    for item in data:

        # 🔥 ENCRYPTION UPDATED WITH NEW FIELD NAMES (Fernet)
        e_material_selection = encrypt_data(str(item.material_selection or 'N/A'), key_bytes)
        e_project_description = encrypt_data(str(item.project_description or 'N/A'), key_bytes)
        e_expected_output_size = encrypt_data(str(item.expected_output_size or 'N/A'), key_bytes)
        e_priority_level = encrypt_data(str(item.priority_level or 'N/A'), key_bytes)

        # 🔥 LOGGING UPDATED
        chain.log_operation('material_selection', e_material_selection)
        chain.log_operation('project_description', e_project_description)
        chain.log_operation('expected_output_size', e_expected_output_size)
        chain.log_operation('priority_level', e_priority_level)

        # 🔥 SAVING ENCRYPTED VALUES UPDATED
        item.encrypted_material_selection = e_material_selection
        item.encrypted_project_description = e_project_description
        item.encrypted_expected_output_size = e_expected_output_size
        item.encrypted_priority_level = e_priority_level

        item.initialization_decryption_key = encoded_key
        item.save()

    return render(request, 'initialization/ad_min_final_report.html', {'data': data})


def getkey_initialization(request, project_id):
    data = printing.objects.get(project_id=project_id)

    if data.initialization_decryption_key:
        encoded_key = data.initialization_decryption_key
    else:
        encoded_key = Fernet.generate_key().decode('utf-8')
        data.initialization_decryption_key = encoded_key

    data.initialization_get_key = True
    data.save()

    send_mail(
        f'initialization: Decryption key',
        f'Hi,\nYour Decryption key for "{data.project_id}" is:\n\n{encoded_key}\n\nUse this key to decrypt the records.\n\nThank You',
        'anvi.aadiv@gmail.com',
        ['harinib21urcw@gmail.com'],
        fail_silently=False,
    )

    messages.info(request, f"Decryption Key sent for {data.project_id} Successfully.")
    return redirect('/ad_min_final_report/')


def decrypt_data_initialization(request, project_id):
    d = printing.objects.get(project_id=project_id)

    if request.method == "POST":

        provided_key_text = request.POST.get('decryption_key', '').strip()
        if not provided_key_text:
            messages.error(request, "Please provide a key.")
            return redirect('/ad_min_final_report/')

        provided_key_bytes = normalize_key(provided_key_text)
        stored_key_bytes = normalize_key(d.initialization_decryption_key)

        if provided_key_bytes != stored_key_bytes:
            messages.error(request, "Wrong Key, kindly enter the correct key.")
            return redirect('/ad_min_final_report/')

        try:
            # 🔥 DECRYPTION UPDATED WITH NEW FIELD NAMES (Fernet)
            d.decrypted_material_selection = decrypt_data(d.encrypted_material_selection, stored_key_bytes)
            d.decrypted_project_description = decrypt_data(d.encrypted_project_description, stored_key_bytes)
            d.decrypted_expected_output_size = decrypt_data(d.encrypted_expected_output_size, stored_key_bytes)
            d.decrypted_priority_level = decrypt_data(d.encrypted_priority_level, stored_key_bytes)

            d.initialization_decrypt = True
            d.save()

            messages.info(request, f'{d.project_id}: Decryption Successful')

        except Exception as e:
            messages.error(request, f'Decryption error: {e}')

    return redirect('/ad_min_final_report/')









# -------------------------------
# SCAN
# -------------------------------
def initialization_scan(request):
    data = printing.objects.all()
    return render(request, "initialization/initialization_scan.html", {'data': data})


from django.shortcuts import redirect
from django.contrib import messages

def initialization_calculation(request, project_id):
    try:
        printing_object = printing.objects.get(project_id=project_id)
    except printing.DoesNotExist:
        messages.error(request, f"{project_id} not found.")
        return redirect("/initialization_scan/")

    # ----------------------------------------------------------
    # 1️⃣ READ INPUTS FROM DATABASE
    # ----------------------------------------------------------
    try:
        material_selection = printing_object.material_selection  # Get the selected material
    except Exception as e:
        messages.error(request, f"Invalid parameters: {e}")
        return redirect("/initialization_scan/")

    # ----------------------------------------------------------
    # ⭐ MODULE 2 — PRINTING PROCESS (STEP 1) — Based on Material Selection
    # ----------------------------------------------------------

    if material_selection == "Robotic Hand":
        # First-layer thickness, nozzle flow rate, curing time, adhesion margin for Robotic Hand
        first_layer_thickness = 0.2  # mm
        nozzle_flow_rate = 50  # mm³/s
        curing_time = 3.0  # s
        adhesion_margin = 99  # percentage

        # Save these values into appropriate fields
        printing_object.a_first_layer_thickness = first_layer_thickness
        printing_object.a_nozzle_flow_rate = nozzle_flow_rate
        printing_object.a_curing_time_hard_resin = curing_time
        printing_object.a_adhesion_margin = adhesion_margin

    elif material_selection == "Robot Leg":
        # First-layer thickness, nozzle flow rate, bed temperature, initial joint clearance for Robot Leg
        first_layer_thickness = 0.25  # mm
        nozzle_flow_rate = 120  # mm³/s
        bed_temperature = 50  # °C
        initial_joint_clearance = 0.35  # mm

        # Save these values into appropriate fields
        printing_object.b_first_layer_thickness = first_layer_thickness
        printing_object.b_nozzle_flow_rate = nozzle_flow_rate
        printing_object.b_bed_temperature = bed_temperature
        printing_object.b_initial_joint_clearance = initial_joint_clearance

    elif material_selection == "Vibration-Absorbing Metamaterial":
        # First-layer thickness, nozzle flow rate, porosity fill ratio, lattice spacing for Vibration-Absorbing Metamaterial
        first_layer_thickness = 0.2  # mm
        nozzle_flow_rate = 56  # mm³/s
        porosity_fill_ratio = 60  # percentage
        lattice_spacing = 2.5  # mm

        # Save these values into appropriate fields
        printing_object.c_first_layer_thickness = first_layer_thickness
        printing_object.c_nozzle_flow_rate = nozzle_flow_rate
        printing_object.c_porosity_fill_ratio = porosity_fill_ratio
        printing_object.c_lattice_spacing = lattice_spacing

    elif material_selection == "Flexible Robot Gripper":
        # First-layer thickness, nozzle flow rate, elastic cure delay, grip pad thickness for Flexible Robot Gripper
        first_layer_thickness = 0.18  # mm
        nozzle_flow_rate = 28.8  # mm³/s
        elastic_cure_delay = 4.0  # s
        grip_pad_thickness = 1.5  # mm

        # Save these values into appropriate fields
        printing_object.d_first_layer_thickness = first_layer_thickness
        printing_object.d_nozzle_flow_rate = nozzle_flow_rate
        printing_object.d_elastic_cure_delay = elastic_cure_delay
        printing_object.d_grip_pad_thickness = grip_pad_thickness

    elif material_selection == "Medical Prosthetic Joint":
        # First-layer thickness, nozzle flow rate, sterility pre-heat, joint clearance for Medical Prosthetic Joint
        first_layer_thickness = 0.22  # mm
        nozzle_flow_rate = 66  # mm³/s
        sterility_pre_heat = 45  # °C
        joint_clearance = 0.23  # mm

        # Save these values into appropriate fields
        printing_object.e_first_layer_thickness = first_layer_thickness
        printing_object.e_nozzle_flow_rate = nozzle_flow_rate
        printing_object.e_sterility_pre_heat = sterility_pre_heat
        printing_object.e_joint_clearance = joint_clearance

    # ----------------------------------------------------------
    # 💾 SAVE VALUES INTO DATABASE
    # ----------------------------------------------------------
    printing_object.initialization_scanned = True
    printing_object.status = "initialization DONE"
    printing_object.save()

    messages.success(request, f"{project_id} :: initialization Calculations Completed Successfully ✅")
    return redirect("/initialization_scan/")





# -------------------------------
# FILE VIEW
# -------------------------------
from django.shortcuts import render
import json


def initialization_file(request):
    data = printing.objects.filter(initialization_decrypt=True)

    final_output = []  # holds card-by-card data

    for obj in data:
        material = obj.material_selection

        # Dictionary for this project card
        results = {"project_id": obj.project_id}

        # --- ROBOTIC HAND ---
        if material == "Robotic Hand":
            results.update({
                "First Layer Thickness (mm)": 0.2,
                "Nozzle Flow Rate (mm³/s)": 50,
                "Curing Time (s)": 3.0,
                "Adhesion Margin (%)": 99,
            })

        # --- ROBOT LEG ---
        elif material == "Robot Leg":
            results.update({
                "First Layer Thickness (mm)": 0.25,
                "Nozzle Flow Rate (mm³/s)": 120,
                "Bed Temperature (°C)": 50,
                "Initial Joint Clearance (mm)": 0.35,
            })

        # --- VIBRATION ABSORBING METAMATERIAL ---
        elif material == "Vibration-Absorbing Metamaterial":
            results.update({
                "First Layer Thickness (mm)": 0.2,
                "Nozzle Flow Rate (mm³/s)": 56,
                "Porosity Fill Ratio (%)": 60,
                "Lattice Spacing (mm)": 2.5,
            })

        # --- FLEXIBLE ROBOT GRIPPER ---
        elif material == "Flexible Robot Gripper":
            results.update({
                "First Layer Thickness (mm)": 0.18,
                "Nozzle Flow Rate (mm³/s)": 28.8,
                "Elastic Cure Delay (s)": 4.0,
                "Grip Pad Thickness (mm)": 1.5,
            })

        # --- MEDICAL PROSTHETIC JOINT ---
        elif material == "Medical Prosthetic Joint":
            results.update({
                "First Layer Thickness (mm)": 0.22,
                "Nozzle Flow Rate (mm³/s)": 66,
                "Sterility Pre-Heat (°C)": 45,
                "Joint Clearance (mm)": 0.23,
            })

        final_output.append(results)

    context = {"final_data": json.dumps(final_output)}
    return render(request, "initialization/initialization_file.html", context)









