from django.shortcuts import render, redirect
from django.contrib import messages
from ad_min.models import inkbit, printing
from django.core.mail import send_mail

# -------------------------------
# HOME
# -------------------------------
def optimization_home(request):
    return render(request, "optimization/optimization_home.html")

# -------------------------------
# REGISTER / LOGIN
# -------------------------------
def optimization_register(request):
    if request.method == 'POST':
        name = request.POST.get('username')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        department = request.POST.get('department')
        print(f"Name: {name}, Email: {email}, Phone: {phone}, Department: {department}")
        inkbit(name=name, email=email, phone=phone, department=department).save()
        messages.success(request, 'optimization Registration Successful, Kindly get the approval from admin for login credentials.')
        return redirect('/')
    return render(request, 'optimization/reg_log.html')

def optimization_login(request):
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
                    messages.info(request, f"{project_id} :: optimization Login Successful")
                    return redirect("/optimization_home/")
                else:
                    messages.info(request, "No printing data found.") 
                    return redirect("/optimization_register/")
            else:
                messages.info(request, "Wrong Credentials")
                return render(request, 'optimization/reg_log.html')
        except inkbit.DoesNotExist:
            messages.info(request, "Wrong Credentials")
            return render(request, 'optimization/reg_log.html')
    return render(request, 'optimization/reg_log.html')

# -------------------------------
# LOGOUT
# -------------------------------
def optimization_logout(request):
    messages.info(request, 'optimization Logout successful')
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

# -------------------------------
# ADMIN FINAL REPORT (ENCRYPT ONLY MATERIAL A..E)
# -------------------------------
def initialization_final_report(request):
    data = printing.objects.all()
    chain = Blockchain()

    if not data.exists():
        return render(request, 'optimization/initialization_final_report.html', {'data': data})

    # Use existing key on first record or generate+save one
    if data[0].optimization_decryption_key and data[0].optimization_decryption_key.strip():
        encoded_key = data[0].optimization_decryption_key
        key_bytes = normalize_key(encoded_key)
    else:
        encoded_key = Fernet.generate_key().decode('utf-8')
        key_bytes = normalize_key(encoded_key)
        data[0].optimization_decryption_key = encoded_key
        data[0].save()

    for item in data:
        # ---------- Material A ----------
        e_a_first_layer_thickness = encrypt_data(str(item.a_first_layer_thickness or 0), key_bytes)
        e_a_nozzle_flow_rate = encrypt_data(str(item.a_nozzle_flow_rate or 0), key_bytes)
        e_a_curing_time_hard_resin = encrypt_data(str(item.a_curing_time_hard_resin or 0), key_bytes)
        e_a_adhesion_margin = encrypt_data(str(item.a_adhesion_margin or 0), key_bytes)

        chain.log_operation('a_first_layer_thickness', e_a_first_layer_thickness)
        chain.log_operation('a_nozzle_flow_rate', e_a_nozzle_flow_rate)
        chain.log_operation('a_curing_time_hard_resin', e_a_curing_time_hard_resin)
        chain.log_operation('a_adhesion_margin', e_a_adhesion_margin)

        item.encrypted_a_first_layer_thickness = e_a_first_layer_thickness
        item.encrypted_a_nozzle_flow_rate = e_a_nozzle_flow_rate
        item.encrypted_a_curing_time_hard_resin = e_a_curing_time_hard_resin
        item.encrypted_a_adhesion_margin = e_a_adhesion_margin

        # ---------- Material B ----------
        e_b_first_layer_thickness = encrypt_data(str(item.b_first_layer_thickness or 0), key_bytes)
        e_b_nozzle_flow_rate = encrypt_data(str(item.b_nozzle_flow_rate or 0), key_bytes)
        e_b_bed_temperature = encrypt_data(str(item.b_bed_temperature or 0), key_bytes)
        e_b_initial_joint_clearance = encrypt_data(str(item.b_initial_joint_clearance or 0), key_bytes)

        chain.log_operation('b_first_layer_thickness', e_b_first_layer_thickness)
        chain.log_operation('b_nozzle_flow_rate', e_b_nozzle_flow_rate)
        chain.log_operation('b_bed_temperature', e_b_bed_temperature)
        chain.log_operation('b_initial_joint_clearance', e_b_initial_joint_clearance)

        item.encrypted_b_first_layer_thickness = e_b_first_layer_thickness
        item.encrypted_b_nozzle_flow_rate = e_b_nozzle_flow_rate
        item.encrypted_b_bed_temperature = e_b_bed_temperature
        item.encrypted_b_initial_joint_clearance = e_b_initial_joint_clearance

        # ---------- Material C ----------
        e_c_first_layer_thickness = encrypt_data(str(item.c_first_layer_thickness or 0), key_bytes)
        e_c_porosity_fill_ratio = encrypt_data(str(item.c_porosity_fill_ratio or 0), key_bytes)
        e_c_nozzle_flow_rate = encrypt_data(str(item.c_nozzle_flow_rate or 0), key_bytes)
        e_c_lattice_spacing = encrypt_data(str(item.c_lattice_spacing or 0), key_bytes)

        chain.log_operation('c_first_layer_thickness', e_c_first_layer_thickness)
        chain.log_operation('c_porosity_fill_ratio', e_c_porosity_fill_ratio)
        chain.log_operation('c_nozzle_flow_rate', e_c_nozzle_flow_rate)
        chain.log_operation('c_lattice_spacing', e_c_lattice_spacing)

        item.encrypted_c_first_layer_thickness = e_c_first_layer_thickness
        item.encrypted_c_porosity_fill_ratio = e_c_porosity_fill_ratio
        item.encrypted_c_nozzle_flow_rate = e_c_nozzle_flow_rate
        item.encrypted_c_lattice_spacing = e_c_lattice_spacing

        # ---------- Material D ----------
        e_d_first_layer_thickness = encrypt_data(str(item.d_first_layer_thickness or 0), key_bytes)
        e_d_nozzle_flow_rate = encrypt_data(str(item.d_nozzle_flow_rate or 0), key_bytes)
        e_d_elastic_cure_delay = encrypt_data(str(item.d_elastic_cure_delay or 0), key_bytes)
        e_d_grip_pad_thickness = encrypt_data(str(item.d_grip_pad_thickness or 0), key_bytes)

        chain.log_operation('d_first_layer_thickness', e_d_first_layer_thickness)
        chain.log_operation('d_nozzle_flow_rate', e_d_nozzle_flow_rate)
        chain.log_operation('d_elastic_cure_delay', e_d_elastic_cure_delay)
        chain.log_operation('d_grip_pad_thickness', e_d_grip_pad_thickness)

        item.encrypted_d_first_layer_thickness = e_d_first_layer_thickness
        item.encrypted_d_nozzle_flow_rate = e_d_nozzle_flow_rate
        item.encrypted_d_elastic_cure_delay = e_d_elastic_cure_delay
        item.encrypted_d_grip_pad_thickness = e_d_grip_pad_thickness

        # ---------- Material E ----------
        e_e_first_layer_thickness = encrypt_data(str(item.e_first_layer_thickness or 0), key_bytes)
        e_e_nozzle_flow_rate = encrypt_data(str(item.e_nozzle_flow_rate or 0), key_bytes)
        e_e_sterility_pre_heat = encrypt_data(str(item.e_sterility_pre_heat or 0), key_bytes)
        e_e_joint_clearance = encrypt_data(str(item.e_joint_clearance or 0), key_bytes)

        chain.log_operation('e_first_layer_thickness', e_e_first_layer_thickness)
        chain.log_operation('e_nozzle_flow_rate', e_e_nozzle_flow_rate)
        chain.log_operation('e_sterility_pre_heat', e_e_sterility_pre_heat)
        chain.log_operation('e_joint_clearance', e_e_joint_clearance)

        item.encrypted_e_first_layer_thickness = e_e_first_layer_thickness
        item.encrypted_e_nozzle_flow_rate = e_e_nozzle_flow_rate
        item.encrypted_e_sterility_pre_heat = e_e_sterility_pre_heat
        item.encrypted_e_joint_clearance = e_e_joint_clearance

        # Save the key reference and persist encrypted fields
        item.optimization_decryption_key = encoded_key
        item.save()

    # (optionally you could pass chain.get_feedback() to template if needed)
    return render(request, 'optimization/initialization_final_report.html', {'data': data})

# -------------------------------
# GET KEY (unchanged except template/redirect uses optimization naming)
# -------------------------------
def getkey_optimization(request, project_id):
    data = printing.objects.get(project_id=project_id)

    if data.optimization_decryption_key:
        encoded_key = data.optimization_decryption_key
    else:
        encoded_key = Fernet.generate_key().decode('utf-8')
        data.optimization_decryption_key = encoded_key

    data.optimization_get_key = True
    data.save()

    send_mail(
        f'optimization: Decryption key',
        f'Hi,\nYour Decryption key for "{data.project_id}" is:\n\n{encoded_key}\n\nUse this key to decrypt the records.\n\nThank You',
        'anvi.aadiv@gmail.com',
        ['harinib21urcw@gmail.com'],
        fail_silently=False,
    )

    messages.info(request, f"Decryption Key sent for {data.project_id} Successfully.")
    return redirect('/initialization_final_report/')

# -------------------------------
# DECRYPT (ONLY MATERIAL A..E)
# -------------------------------
def decrypt_data_optimization(request, project_id):
    d = printing.objects.get(project_id=project_id)

    if request.method == "POST":

        provided_key_text = request.POST.get('decryption_key', '').strip()
        if not provided_key_text:
            messages.error(request, "Please provide a key.")
            return redirect('/initialization_final_report/')

        provided_key_bytes = normalize_key(provided_key_text)
        stored_key_bytes = normalize_key(d.optimization_decryption_key)

        if provided_key_bytes != stored_key_bytes:
            messages.error(request, "Wrong Key, kindly enter the correct key.")
            return redirect('/initialization_final_report/')

        try:
            # ---------- Material A ----------
            d.decrypted_a_first_layer_thickness = float(decrypt_data(d.encrypted_a_first_layer_thickness, stored_key_bytes))
            d.decrypted_a_nozzle_flow_rate = float(decrypt_data(d.encrypted_a_nozzle_flow_rate, stored_key_bytes))
            d.decrypted_a_curing_time_hard_resin = float(decrypt_data(d.encrypted_a_curing_time_hard_resin, stored_key_bytes))
            d.decrypted_a_adhesion_margin = float(decrypt_data(d.encrypted_a_adhesion_margin, stored_key_bytes))

            # ---------- Material B ----------
            d.decrypted_b_first_layer_thickness = float(decrypt_data(d.encrypted_b_first_layer_thickness, stored_key_bytes))
            d.decrypted_b_nozzle_flow_rate = float(decrypt_data(d.encrypted_b_nozzle_flow_rate, stored_key_bytes))
            d.decrypted_b_bed_temperature = float(decrypt_data(d.encrypted_b_bed_temperature, stored_key_bytes))
            d.decrypted_b_initial_joint_clearance = float(decrypt_data(d.encrypted_b_initial_joint_clearance, stored_key_bytes))

            # ---------- Material C ----------
            d.decrypted_c_first_layer_thickness = float(decrypt_data(d.encrypted_c_first_layer_thickness, stored_key_bytes))
            d.decrypted_c_porosity_fill_ratio = float(decrypt_data(d.encrypted_c_porosity_fill_ratio, stored_key_bytes))
            d.decrypted_c_nozzle_flow_rate = float(decrypt_data(d.encrypted_c_nozzle_flow_rate, stored_key_bytes))
            d.decrypted_c_lattice_spacing = float(decrypt_data(d.encrypted_c_lattice_spacing, stored_key_bytes))

            # ---------- Material D ----------
            d.decrypted_d_first_layer_thickness = float(decrypt_data(d.encrypted_d_first_layer_thickness, stored_key_bytes))
            d.decrypted_d_nozzle_flow_rate = float(decrypt_data(d.encrypted_d_nozzle_flow_rate, stored_key_bytes))
            d.decrypted_d_elastic_cure_delay = float(decrypt_data(d.encrypted_d_elastic_cure_delay, stored_key_bytes))
            d.decrypted_d_grip_pad_thickness = float(decrypt_data(d.encrypted_d_grip_pad_thickness, stored_key_bytes))

            # ---------- Material E ----------
            d.decrypted_e_first_layer_thickness = float(decrypt_data(d.encrypted_e_first_layer_thickness, stored_key_bytes))
            d.decrypted_e_nozzle_flow_rate = float(decrypt_data(d.encrypted_e_nozzle_flow_rate, stored_key_bytes))
            d.decrypted_e_sterility_pre_heat = float(decrypt_data(d.encrypted_e_sterility_pre_heat, stored_key_bytes))
            d.decrypted_e_joint_clearance = float(decrypt_data(d.encrypted_e_joint_clearance, stored_key_bytes))

            d.optimization_decrypt = True
            d.save()

            messages.info(request, f'{d.project_id}: Decryption Successful')

        except Exception as e:
            messages.error(request, f'Decryption error: {e}')

    return redirect('/initialization_final_report/')









# -------------------------------
# SCAN
# -------------------------------
def optimization_scan(request):
    data = printing.objects.all()
    return render(request, "optimization/optimization_scan.html", {'data': data})



from django.shortcuts import redirect
from django.contrib import messages

def optimization_calculation(request, project_id):
    try:
        printing_object = printing.objects.get(project_id=project_id)
    except printing.DoesNotExist:
        messages.error(request, f"{project_id} not found.")
        return redirect("/optimization_scan/")

    material_selection = printing_object.material_selection

    # ⭐ MATERIAL A — ROBOTIC HAND ⭐
    if material_selection == "Robotic Hand":
        printing_object.a_layer_thickness_adjustment = -5
        printing_object.a_camera_correction_offset = 0.03
        printing_object.a_material_switching_time = 2
        printing_object.a_inter_layer_cooling_time = 1.5

    # ⭐ MATERIAL B — ROBOT LEG ⭐
    elif material_selection == "Robot Leg":
        printing_object.b_layer_thickness_adjustment = 2
        printing_object.b_camera_correction_offset = 0.02
        printing_object.b_seam_compensation = 0.05
        printing_object.b_cooling_time = 2.0

    # ⭐ MATERIAL C — VIBRATION METAMATERIAL ⭐
    elif material_selection == "Vibration Metamaterial":
        printing_object.c_layer_thickness_adjustment = 1
        printing_object.c_camera_correction_offset = 0.04
        printing_object.c_lattice_orientation_correction = 2
        printing_object.c_material_blend_ratio = "30% : 70%"

    # ⭐ MATERIAL D — FLEXIBLE GRIPPER ⭐
    elif material_selection == "Flexible Robot Gripper":
        printing_object.d_layer_thickness_adjustment = -3
        printing_object.d_camera_correction_offset = 0.035
        printing_object.d_soft_region_overlap = 0.2
        printing_object.d_hold_time_per_layer = 2.5

    # ⭐ MATERIAL E — PROSTHETIC JOINT ⭐
    elif material_selection == "Medical Prosthetic Joint":
        printing_object.e_layer_thickness_adjustment = 0
        printing_object.e_camera_correction_offset = 0.025
        printing_object.e_micro_gap_fill_flow = 5
        printing_object.e_thermal_compensation = 1.2

    # SAVE
    printing_object.optimization_scanned = True
    printing_object.status = "optimization DONE"
    printing_object.save()

    messages.success(request, f"{project_id} :: Optimization Completed Successfully ✅")
    return redirect("/optimization_scan/")






# -------------------------------
# FILE VIEW
# -------------------------------
from django.shortcuts import render
import json


def optimization_file(request):
    data = printing.objects.filter(optimization_decrypt=True)

    final_output = []

    for obj in data:
        material = obj.material_selection

        results = {"project_id": obj.project_id}

        # ---------- MATERIAL A ----------
        if material == "Robotic Hand":
            results.update({
                "Layer Thickness Adjustment (%)": obj.a_layer_thickness_adjustment,
                "Camera Correction Offset (mm)": obj.a_camera_correction_offset,
                "Material Switching Time (s)": obj.a_material_switching_time,
                "Inter-Layer Cooling Time (s)": obj.a_inter_layer_cooling_time,
            })

        # ---------- MATERIAL B ----------
        elif material == "Robot Leg":
            results.update({
                "Layer Thickness Adjustment (%)": obj.b_layer_thickness_adjustment,
                "Camera Correction Offset (mm)": obj.b_camera_correction_offset,
                "Seam Compensation (mm)": obj.b_seam_compensation,
                "Cooling Time (s)": obj.b_cooling_time,
            })

        # ---------- MATERIAL C ----------
        elif material == "Vibration Metamaterial":
            results.update({
                "Layer Thickness Adjustment (%)": obj.c_layer_thickness_adjustment,
                "Camera Correction Offset (mm)": obj.c_camera_correction_offset,
                "Lattice Orientation Correction (°)": obj.c_lattice_orientation_correction,
                "Material Blend Ratio": obj.c_material_blend_ratio,
            })

        # ---------- MATERIAL D ----------
        elif material == "Flexible Robot Gripper":
            results.update({
                "Layer Thickness Adjustment (%)": obj.d_layer_thickness_adjustment,
                "Camera Correction Offset (mm)": obj.d_camera_correction_offset,
                "Soft Region Overlap (mm)": obj.d_soft_region_overlap,
                "Hold Time per Layer (s)": obj.d_hold_time_per_layer,
            })

        # ---------- MATERIAL E ----------
        elif material == "Medical Prosthetic Joint":
            results.update({
                "Layer Thickness Adjustment (%)": obj.e_layer_thickness_adjustment,
                "Camera Correction Offset (mm)": obj.e_camera_correction_offset,
                "Micro-Gap Fill Flow (mm³/s)": obj.e_micro_gap_fill_flow,
                "Thermal Compensation (%)": obj.e_thermal_compensation,
            })

        final_output.append(results)

    context = {"final_data": json.dumps(final_output)}
    return render(request, "optimization/optimization_file.html", context)







