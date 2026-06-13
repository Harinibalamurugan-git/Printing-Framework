from django.shortcuts import render, redirect
from django.contrib import messages
from ad_min.models import inkbit, printing
from django.core.mail import send_mail

# -------------------------------
# HOME
# -------------------------------
def finalization_home(request):
    return render(request, "finalization/finalization_home.html")

# -------------------------------
# REGISTER / LOGIN
# -------------------------------
def finalization_register(request):
    if request.method == 'POST':
        name = request.POST.get('username')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        department = request.POST.get('department')
        print(f"Name: {name}, Email: {email}, Phone: {phone}, Department: {department}")
        inkbit(name=name, email=email, phone=phone, department=department).save()
        messages.success(request, 'finalization Registration Successful, Kindly get the approval from admin for login credentials.')
        return redirect('/')
    return render(request, 'finalization/reg_log.html')

def finalization_login(request):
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
                    messages.info(request, f"{project_id} :: finalization Login Successful")
                    return redirect("/finalization_home/")
                else:
                    messages.info(request, "No printing data found.") 
                    return redirect("/finalization_register/")
            else:
                messages.info(request, "Wrong Credentials")
                return render(request, 'finalization/reg_log.html')
        except inkbit.DoesNotExist:
            messages.info(request, "Wrong Credentials")
            return render(request, 'finalization/reg_log.html')
    return render(request, 'finalization/reg_log.html')

# -------------------------------
# LOGOUT
# -------------------------------
def finalization_logout(request):
    messages.info(request, 'finalization Logout successful')
    return redirect('/')


import base64
import datetime
from cryptography.fernet import Fernet
from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail


class Blockchain:
    def __init__(self):
        self.logs = []

    def log_operation(self, label, encrypted_value):
        self.logs.append({
            'timestamp': str(datetime.datetime.now()),
            'label': label,
            'encrypted_value': encrypted_value
        })


def normalize_key(maybe_key):
    if not maybe_key:
        raise ValueError("No key provided")

    if isinstance(maybe_key, (bytes, bytearray)):
        kstr = maybe_key.decode('utf-8', errors='ignore')
    else:
        kstr = str(maybe_key)

    kstr = kstr.strip()

    try:
        decoded = base64.urlsafe_b64decode(kstr)
        if len(decoded) == 32:
            return kstr.encode('utf-8')
    except Exception:
        pass

    raw = kstr.encode('utf-8')
    raw32 = raw.ljust(32, b'0')[:32]
    key = base64.urlsafe_b64encode(raw32)
    return key


def encrypt_data(plain_text, key_bytes):
    key = normalize_key(key_bytes)
    f = Fernet(key)
    token = f.encrypt(str(plain_text).encode('utf-8'))
    return token.decode('utf-8')


def decrypt_data(encrypted_text, key_bytes):
    if not encrypted_text:
        raise ValueError("No encrypted data provided")

    key = normalize_key(key_bytes)
    f = Fernet(key)

    try:
        plain = f.decrypt(encrypted_text.encode('utf-8'))
    except Exception as e:
        raise ValueError(f"Decryption failed: {e}")

    return plain.decode('utf-8')


# ==========================================================
# 🔥 MAIN FINALIZATION FUNCTION (RENAMED)
# ==========================================================
def optimization_final_report(request):
    data = printing.objects.all()
    chain = Blockchain()

    if not data.exists():
        return render(request, 'finalization/optimization_final_report.html', {'data': data})

    # pick key
    if data[0].finalization_decryption_key:
        encoded_key = data[0].finalization_decryption_key
    else:
        encoded_key = Fernet.generate_key().decode('utf-8')
        data[0].finalization_decryption_key = encoded_key
        data[0].save()

    key_bytes = normalize_key(encoded_key)

    # ======================================================
    # 🔥 Encrypt all finalization material fields (A – E)
    # ======================================================
    for item in data:

        # ---------- MATERIAL A ----------
        item.encrypted_a_layer_thickness_adjustment = encrypt_data(item.a_layer_thickness_adjustment, key_bytes)
        item.encrypted_a_camera_correction_offset = encrypt_data(item.a_camera_correction_offset, key_bytes)
        item.encrypted_a_material_switching_time = encrypt_data(item.a_material_switching_time, key_bytes)
        item.encrypted_a_inter_layer_cooling_time = encrypt_data(item.a_inter_layer_cooling_time, key_bytes)

        # ---------- MATERIAL B ----------
        item.encrypted_b_layer_thickness_adjustment = encrypt_data(item.b_layer_thickness_adjustment, key_bytes)
        item.encrypted_b_camera_correction_offset = encrypt_data(item.b_camera_correction_offset, key_bytes)
        item.encrypted_b_seam_compensation = encrypt_data(item.b_seam_compensation, key_bytes)
        item.encrypted_b_cooling_time = encrypt_data(item.b_cooling_time, key_bytes)

        # ---------- MATERIAL C ----------
        item.encrypted_c_layer_thickness_adjustment = encrypt_data(item.c_layer_thickness_adjustment, key_bytes)
        item.encrypted_c_camera_correction_offset = encrypt_data(item.c_camera_correction_offset, key_bytes)
        item.encrypted_c_lattice_orientation_correction = encrypt_data(item.c_lattice_orientation_correction, key_bytes)
        item.encrypted_c_material_blend_ratio = encrypt_data(item.c_material_blend_ratio, key_bytes)

        # ---------- MATERIAL D ----------
        item.encrypted_d_layer_thickness_adjustment = encrypt_data(item.d_layer_thickness_adjustment, key_bytes)
        item.encrypted_d_camera_correction_offset = encrypt_data(item.d_camera_correction_offset, key_bytes)
        item.encrypted_d_soft_region_overlap = encrypt_data(item.d_soft_region_overlap, key_bytes)
        item.encrypted_d_hold_time_per_layer = encrypt_data(item.d_hold_time_per_layer, key_bytes)

        # ---------- MATERIAL E ----------
        item.encrypted_e_layer_thickness_adjustment = encrypt_data(item.e_layer_thickness_adjustment, key_bytes)
        item.encrypted_e_camera_correction_offset = encrypt_data(item.e_camera_correction_offset, key_bytes)
        item.encrypted_e_micro_gap_fill_flow = encrypt_data(item.e_micro_gap_fill_flow, key_bytes)
        item.encrypted_e_thermal_compensation = encrypt_data(item.e_thermal_compensation, key_bytes)

        item.finalization_decryption_key = encoded_key
        item.save()

    return render(request, 'finalization/optimization_final_report.html', {'data': data})


# ==========================================================
# 🔥 SEND-KEY FUNCTION (unchanged)
# ==========================================================
def getkey_finalization(request, project_id):
    d = printing.objects.get(project_id=project_id)

    if not d.finalization_decryption_key:
        d.finalization_decryption_key = Fernet.generate_key().decode('utf-8')

    d.finalization_get_key = True
    d.save()

    send_mail(
        "Finalization: Decryption Key",
        f"Hi,\nYour Finalization Decryption Key for {project_id}:\n\n{d.finalization_decryption_key}",
        "anvi.aadiv@gmail.com",
        ["harinib21urcw@gmail.com"],
        fail_silently=False,
    )

    messages.info(request, f"Key sent for {project_id}")
    return redirect('/optimization_final_report/')


# ==========================================================
# 🔥 DECRYPT FUNCTION (A – E FIELDS)
# ==========================================================
def decrypt_data_finalization(request, project_id):
    d = printing.objects.get(project_id=project_id)

    if request.method == "POST":
        provided_key = request.POST.get("decryption_key", "").strip()

        if not provided_key:
            messages.error(request, "Please provide a key.")
            return redirect('/optimization_final_report/')

        provided_key_bytes = normalize_key(provided_key)
        stored_key_bytes = normalize_key(d.finalization_decryption_key)

        if provided_key_bytes != stored_key_bytes:
            messages.error(request, "Wrong Key entered.")
            return redirect('/optimization_final_report/')

        # 🔥 DECRYPT MATERIAL A
        d.decrypted_a_layer_thickness_adjustment = decrypt_data(d.encrypted_a_layer_thickness_adjustment, stored_key_bytes)
        d.decrypted_a_camera_correction_offset = decrypt_data(d.encrypted_a_camera_correction_offset, stored_key_bytes)
        d.decrypted_a_material_switching_time = decrypt_data(d.encrypted_a_material_switching_time, stored_key_bytes)
        d.decrypted_a_inter_layer_cooling_time = decrypt_data(d.encrypted_a_inter_layer_cooling_time, stored_key_bytes)

        # 🔥 DECRYPT MATERIAL B
        d.decrypted_b_layer_thickness_adjustment = decrypt_data(d.encrypted_b_layer_thickness_adjustment, stored_key_bytes)
        d.decrypted_b_camera_correction_offset = decrypt_data(d.encrypted_b_camera_correction_offset, stored_key_bytes)
        d.decrypted_b_seam_compensation = decrypt_data(d.encrypted_b_seam_compensation, stored_key_bytes)
        d.decrypted_b_cooling_time = decrypt_data(d.encrypted_b_cooling_time, stored_key_bytes)

        # 🔥 DECRYPT MATERIAL C
        d.decrypted_c_layer_thickness_adjustment = decrypt_data(d.encrypted_c_layer_thickness_adjustment, stored_key_bytes)
        d.decrypted_c_camera_correction_offset = decrypt_data(d.encrypted_c_camera_correction_offset, stored_key_bytes)
        d.decrypted_c_lattice_orientation_correction = decrypt_data(d.encrypted_c_lattice_orientation_correction, stored_key_bytes)
        d.decrypted_c_material_blend_ratio = decrypt_data(d.encrypted_c_material_blend_ratio, stored_key_bytes)

        # 🔥 DECRYPT MATERIAL D
        d.decrypted_d_layer_thickness_adjustment = decrypt_data(d.encrypted_d_layer_thickness_adjustment, stored_key_bytes)
        d.decrypted_d_camera_correction_offset = decrypt_data(d.encrypted_d_camera_correction_offset, stored_key_bytes)
        d.decrypted_d_soft_region_overlap = decrypt_data(d.encrypted_d_soft_region_overlap, stored_key_bytes)
        d.decrypted_d_hold_time_per_layer = decrypt_data(d.encrypted_d_hold_time_per_layer, stored_key_bytes)

        # 🔥 DECRYPT MATERIAL E
        d.decrypted_e_layer_thickness_adjustment = decrypt_data(d.encrypted_e_layer_thickness_adjustment, stored_key_bytes)
        d.decrypted_e_camera_correction_offset = decrypt_data(d.encrypted_e_camera_correction_offset, stored_key_bytes)
        d.decrypted_e_micro_gap_fill_flow = decrypt_data(d.encrypted_e_micro_gap_fill_flow, stored_key_bytes)
        d.decrypted_e_thermal_compensation = decrypt_data(d.encrypted_e_thermal_compensation, stored_key_bytes)

        d.finalization_decrypt = True
        d.save()

        messages.info(request, f"{project_id}: Decryption Successful")

    return redirect('/optimization_final_report/')










# -------------------------------
# SCAN
# -------------------------------
def finalization_scan(request):
    data = printing.objects.all()
    return render(request, "finalization/finalization_scan.html", {'data': data})



from django.shortcuts import redirect
from django.contrib import messages


def finalization_calculation(request, project_id):
    try:
        printing_object = printing.objects.get(project_id=project_id)
    except printing.DoesNotExist:
        messages.error(request, f"{project_id} not found.")
        return redirect("/finalization_scan/")

    material_selection = printing_object.material_selection

    # ⭐ MATERIAL A — ROBOTIC HAND ⭐
    if material_selection == "Robotic Hand":
        printing_object.a_final_curing_cycle = 3.9
        printing_object.a_shrinkage_correction = 0.5
        printing_object.a_surface_smoothing_passes = 2
        printing_object.a_fit_tolerance = "±0.1 mm"

    # ⭐ MATERIAL B — ROBOT LEG ⭐
    elif material_selection == "Robot Leg":
        printing_object.b_final_curing_cycle = 3.0
        printing_object.b_shrinkage_correction = 0.96
        printing_object.b_support_removal_time = 30
        printing_object.b_load_bearing_test = 220

    # ⭐ MATERIAL C — VIBRATION METAMATERIAL ⭐
    elif material_selection == "Vibration Metamaterial":
        printing_object.c_final_curing_cycle = 4.0
        printing_object.c_lattice_shrinkage_correction = 0.03
        printing_object.c_bonding_check_score = 85
        printing_object.c_mass_check = 15.2

    # ⭐ MATERIAL D — FLEXIBLE GRIPPER ⭐
    elif material_selection == "Flexible Robot Gripper":
        printing_object.d_final_curing_cycle = 5.0
        printing_object.d_elastic_recovery = 95
        printing_object.d_edge_finishing = 1
        printing_object.d_pad_adhesion = 12

    # ⭐ MATERIAL E — PROSTHETIC JOINT ⭐
    elif material_selection == "Medical Prosthetic Joint":
        printing_object.e_final_curing_cycle = 3.5
        printing_object.e_sterility_bake = "50°C / 10 min"
        printing_object.e_micro_gap_final_measure = 0.03
        printing_object.e_rotation_smoothness = 90

    printing_object.finalization_scanned = True
    printing_object.status = "finalization DONE"
    printing_object.save()

    messages.success(request, f"{project_id} :: Finalization Completed Successfully ✅")
    return redirect("/finalization_scan/")







# -------------------------------
# FILE VIEW
# -------------------------------
from django.shortcuts import render
import json



def finalization_file(request):
    data = printing.objects.filter(finalization_decrypt=True)

    final_output = []

    for obj in data:
        material = obj.material_selection

        results = {"project_id": obj.project_id}

        # ---------- MATERIAL A ----------
        if material == "Robotic Hand":
            results.update({
                "Final Curing Cycle (s)": obj.a_final_curing_cycle,
                "Shrinkage Correction (mm)": obj.a_shrinkage_correction,
                "Smoothing Passes": obj.a_surface_smoothing_passes,
                "Fit Tolerance": obj.a_fit_tolerance,
            })

        # ---------- MATERIAL B ----------
        elif material == "Robot Leg":
            results.update({
                "Final Curing Cycle (s)": obj.b_final_curing_cycle,
                "Shrinkage Correction (mm)": obj.b_shrinkage_correction,
                "Support Removal Time (s)": obj.b_support_removal_time,
                "Load Bearing Test (N)": obj.b_load_bearing_test,
            })

        # ---------- MATERIAL C ----------
        elif material == "Vibration Metamaterial":
            results.update({
                "Final Curing Cycle (s)": obj.c_final_curing_cycle,
                "Lattice Shrinkage Correction (mm)": obj.c_lattice_shrinkage_correction,
                "Bonding Check Score": obj.c_bonding_check_score,
                "Mass Check (g)": obj.c_mass_check,
            })

        # ---------- MATERIAL D ----------
        elif material == "Flexible Robot Gripper":
            results.update({
                "Final Curing Cycle (s)": obj.d_final_curing_cycle,
                "Elastic Recovery (%)": obj.d_elastic_recovery,
                "Edge Finishing Passes": obj.d_edge_finishing,
                "Pad Adhesion (N)": obj.d_pad_adhesion,
            })

        # ---------- MATERIAL E ----------
        elif material == "Medical Prosthetic Joint":
            results.update({
                "Final Curing Cycle (s)": obj.e_final_curing_cycle,
                "Sterility Bake": obj.e_sterility_bake,
                "Micro Gap Measure (mm)": obj.e_micro_gap_final_measure,
                "Rotation Smoothness (%)": obj.e_rotation_smoothness,
            })

        final_output.append(results)

    context = {"final_data": json.dumps(final_output)}
    return render(request, "finalization/finalization_file.html", context)







