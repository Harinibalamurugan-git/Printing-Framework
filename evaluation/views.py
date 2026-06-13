from django.shortcuts import render, redirect
from django.contrib import messages
from ad_min.models import inkbit, printing
from django.core.mail import send_mail

# -------------------------------
# HOME
# -------------------------------
def evaluation_home(request):
    return render(request, "evaluation/evaluation_home.html")

# -------------------------------
# REGISTER / LOGIN
# -------------------------------
def evaluation_register(request):
    if request.method == 'POST':
        name = request.POST.get('username')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        department = request.POST.get('department')
        print(f"Name: {name}, Email: {email}, Phone: {phone}, Department: {department}")
        inkbit(name=name, email=email, phone=phone, department=department).save()
        messages.success(request, 'evaluation Registration Successful, Kindly get the approval from admin for login credentials.')
        return redirect('/')
    return render(request, 'evaluation/reg_log.html')

def evaluation_login(request):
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
                    messages.info(request, f"{project_id} :: evaluation Login Successful")
                    return redirect("/evaluation_home/")
                else:
                    messages.info(request, "No printing data found.") 
                    return redirect("/evaluation_register/")
            else:
                messages.info(request, "Wrong Credentials")
                return render(request, 'evaluation/reg_log.html')
        except inkbit.DoesNotExist:
            messages.info(request, "Wrong Credentials")
            return render(request, 'evaluation/reg_log.html')
    return render(request, 'evaluation/reg_log.html')

# -------------------------------
# LOGOUT
# -------------------------------
def evaluation_logout(request):
    messages.info(request, 'evaluation Logout successful')
    return redirect('/')


import base64
import datetime
from cryptography.fernet import Fernet
from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail


# ==========================================================
# SIMPLE BLOCKCHAIN LOGGING
# ==========================================================
class Blockchain:
    def __init__(self):
        self.logs = []

    def log_operation(self, label, encrypted_value):
        self.logs.append({
            'timestamp': str(datetime.datetime.now()),
            'label': label,
            'encrypted_value': encrypted_value
        })


# ==========================================================
# NORMALIZE KEY
# ==========================================================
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
    except:
        pass

    raw = kstr.encode('utf-8')
    raw32 = raw.ljust(32, b'0')[:32]
    key = base64.urlsafe_b64encode(raw32)
    return key


# ==========================================================
# ENCRYPT / DECRYPT HELPERS
# ==========================================================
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
# MAIN EVALUATION FINAL REPORT
# ==========================================================
def finalization_final_report(request):
    data = printing.objects.all()
    chain = Blockchain()

    if not data.exists():
        return render(request, 'evaluation/finalization_final_report.html', {'data': data})

    # Pick key
    if data[0].evaluation_decryption_key:
        encoded_key = data[0].evaluation_decryption_key
    else:
        encoded_key = Fernet.generate_key().decode('utf-8')
        data[0].evaluation_decryption_key = encoded_key
        data[0].save()

    key_bytes = normalize_key(encoded_key)

    # ======================================================
    # 🔥 Encrypt Evaluation Material fields (A – E)
    # ======================================================
    for item in data:

        # ---------- MATERIAL A (Robotic Hand) ----------
        item.encrypted_a_final_curing_cycle = encrypt_data(item.a_final_curing_cycle, key_bytes)
        item.encrypted_a_shrinkage_correction = encrypt_data(item.a_shrinkage_correction, key_bytes)
        item.encrypted_a_surface_smoothing_passes = encrypt_data(item.a_surface_smoothing_passes, key_bytes)
        item.encrypted_a_fit_tolerance = encrypt_data(item.a_fit_tolerance, key_bytes)

        # ---------- MATERIAL B (Robot Leg) ----------
        item.encrypted_b_final_curing_cycle = encrypt_data(item.b_final_curing_cycle, key_bytes)
        item.encrypted_b_shrinkage_correction = encrypt_data(item.b_shrinkage_correction, key_bytes)
        item.encrypted_b_support_removal_time = encrypt_data(item.b_support_removal_time, key_bytes)
        item.encrypted_b_load_bearing_test = encrypt_data(item.b_load_bearing_test, key_bytes)

        # ---------- MATERIAL C (Vibration Metamaterial) ----------
        item.encrypted_c_final_curing_cycle = encrypt_data(item.c_final_curing_cycle, key_bytes)
        item.encrypted_c_lattice_shrinkage_correction = encrypt_data(item.c_lattice_shrinkage_correction, key_bytes)
        item.encrypted_c_bonding_check_score = encrypt_data(item.c_bonding_check_score, key_bytes)
        item.encrypted_c_mass_check = encrypt_data(item.c_mass_check, key_bytes)

        # ---------- MATERIAL D (Flexible Gripper) ----------
        item.encrypted_d_final_curing_cycle = encrypt_data(item.d_final_curing_cycle, key_bytes)
        item.encrypted_d_elastic_recovery = encrypt_data(item.d_elastic_recovery, key_bytes)
        item.encrypted_d_edge_finishing = encrypt_data(item.d_edge_finishing, key_bytes)
        item.encrypted_d_pad_adhesion = encrypt_data(item.d_pad_adhesion, key_bytes)

        # ---------- MATERIAL E (Prosthetic Joint) ----------
        item.encrypted_e_final_curing_cycle = encrypt_data(item.e_final_curing_cycle, key_bytes)
        item.encrypted_e_sterility_bake = encrypt_data(item.e_sterility_bake, key_bytes)
        item.encrypted_e_micro_gap_final_measure = encrypt_data(item.e_micro_gap_final_measure, key_bytes)
        item.encrypted_e_rotation_smoothness = encrypt_data(item.e_rotation_smoothness, key_bytes)

        item.evaluation_decryption_key = encoded_key
        item.save()

    return render(request, 'evaluation/finalization_final_report.html', {'data': data})


# ==========================================================
# SEND KEY
# ==========================================================
def getkey_evaluation(request, project_id):
    d = printing.objects.get(project_id=project_id)

    if not d.evaluation_decryption_key:
        d.evaluation_decryption_key = Fernet.generate_key().decode('utf-8')

    d.evaluation_get_key = True
    d.save()

    send_mail(
        "Evaluation Module: Decryption Key",
        f"Hi,\nYour Evaluation Decryption Key for {project_id}:\n\n{d.evaluation_decryption_key}",
        "anvi.aadiv@gmail.com",
        ["harinib21urcw@gmail.com"],
        fail_silently=False,
    )

    messages.info(request, f"Key sent for {project_id}")
    return redirect('/finalization_final_report/')


# ==========================================================
# DECRYPT FUNCTION (A – E)
# ==========================================================
def decrypt_data_evaluation(request, project_id):
    d = printing.objects.get(project_id=project_id)

    if request.method == "POST":
        provided_key = request.POST.get("decryption_key", "").strip()

        if not provided_key:
            messages.error(request, "Please provide a key.")
            return redirect('/finalization_final_report/')

        provided_key_bytes = normalize_key(provided_key)
        stored_key_bytes = normalize_key(d.evaluation_decryption_key)

        if provided_key_bytes != stored_key_bytes:
            messages.error(request, "Wrong Key entered.")
            return redirect('/finalization_final_report/')

        # ---------- MATERIAL A ----------
        d.decrypted_a_final_curing_cycle = decrypt_data(d.encrypted_a_final_curing_cycle, stored_key_bytes)
        d.decrypted_a_shrinkage_correction = decrypt_data(d.encrypted_a_shrinkage_correction, stored_key_bytes)
        d.decrypted_a_surface_smoothing_passes = decrypt_data(d.encrypted_a_surface_smoothing_passes, stored_key_bytes)
        d.decrypted_a_fit_tolerance = decrypt_data(d.encrypted_a_fit_tolerance, stored_key_bytes)

        # ---------- MATERIAL B ----------
        d.decrypted_b_final_curing_cycle = decrypt_data(d.encrypted_b_final_curing_cycle, stored_key_bytes)
        d.decrypted_b_shrinkage_correction = decrypt_data(d.encrypted_b_shrinkage_correction, stored_key_bytes)
        d.decrypted_b_support_removal_time = decrypt_data(d.encrypted_b_support_removal_time, stored_key_bytes)
        d.decrypted_b_load_bearing_test = decrypt_data(d.encrypted_b_load_bearing_test, stored_key_bytes)

        # ---------- MATERIAL C ----------
        d.decrypted_c_final_curing_cycle = decrypt_data(d.encrypted_c_final_curing_cycle, stored_key_bytes)
        d.decrypted_c_lattice_shrinkage_correction = decrypt_data(d.encrypted_c_lattice_shrinkage_correction, stored_key_bytes)
        d.decrypted_c_bonding_check_score = decrypt_data(d.encrypted_c_bonding_check_score, stored_key_bytes)
        d.decrypted_c_mass_check = decrypt_data(d.encrypted_c_mass_check, stored_key_bytes)

        # ---------- MATERIAL D ----------
        d.decrypted_d_final_curing_cycle = decrypt_data(d.encrypted_d_final_curing_cycle, stored_key_bytes)
        d.decrypted_d_elastic_recovery = decrypt_data(d.encrypted_d_elastic_recovery, stored_key_bytes)
        d.decrypted_d_edge_finishing = decrypt_data(d.encrypted_d_edge_finishing, stored_key_bytes)
        d.decrypted_d_pad_adhesion = decrypt_data(d.encrypted_d_pad_adhesion, stored_key_bytes)

        # ---------- MATERIAL E ----------
        d.decrypted_e_final_curing_cycle = decrypt_data(d.encrypted_e_final_curing_cycle, stored_key_bytes)
        d.decrypted_e_sterility_bake = decrypt_data(d.encrypted_e_sterility_bake, stored_key_bytes)
        d.decrypted_e_micro_gap_final_measure = decrypt_data(d.encrypted_e_micro_gap_final_measure, stored_key_bytes)
        d.decrypted_e_rotation_smoothness = decrypt_data(d.encrypted_e_rotation_smoothness, stored_key_bytes)

        d.evaluation_decrypt = True
        d.save()

        messages.info(request, f"{project_id}: Decryption Successful")

    return redirect('/finalization_final_report/')



# -------------------------------
# SCAN
# -------------------------------
def evaluation_scan(request):
    data = printing.objects.all()
    return render(request, "evaluation/evaluation_scan.html", {'data': data})




from django.shortcuts import redirect
from django.contrib import messages
import pandas as pd
from sklearn.ensemble import RandomForestRegressor



import re

def clean_number(value):
    """Extract numeric part safely and convert to float."""
    if value is None:
        return 0.0
    value = str(value)
    number = re.findall(r"[-+]?\d*\.\d+|\d+", value)  # extract numbers
    return float(number[0]) if number else 0.0




from sklearn.ensemble import GradientBoostingRegressor

def evaluation_calculation(request, project_id):
    try:
        printing_object = printing.objects.get(project_id=project_id)
    except printing.DoesNotExist:
        messages.error(request, f"{project_id} not found.")
        return redirect("/evaluation_scan/")

    # Load CSV
    csv_path = r"D:\inkbit\inkbit.csv"
    df = pd.read_csv(csv_path)

    # Feature Inputs
    feature_columns = [
        "a_first_layer_thickness","a_nozzle_flow_rate","a_curing_time_hard_resin","a_adhesion_margin",
        "b_first_layer_thickness","b_nozzle_flow_rate","b_bed_temperature","b_initial_joint_clearance",
        "c_first_layer_thickness","c_porosity_fill_ratio","c_nozzle_flow_rate","c_lattice_spacing",
        "d_first_layer_thickness","d_nozzle_flow_rate","d_elastic_cure_delay","d_grip_pad_thickness",
        "e_first_layer_thickness","e_nozzle_flow_rate","e_sterility_pre_heat","e_joint_clearance",

        "a_layer_thickness_adjustment","a_camera_correction_offset","a_material_switching_time","a_inter_layer_cooling_time",
        "b_layer_thickness_adjustment","b_camera_correction_offset","b_seam_compensation","b_cooling_time",
        "c_layer_thickness_adjustment","c_camera_correction_offset","c_lattice_orientation_correction","c_material_blend_ratio",
        "d_layer_thickness_adjustment","d_camera_correction_offset","d_soft_region_overlap","d_hold_time_per_layer",
        "e_layer_thickness_adjustment","e_camera_correction_offset","e_micro_gap_fill_flow","e_thermal_compensation",

        "a_final_curing_cycle","a_shrinkage_correction","a_surface_smoothing_passes","a_fit_tolerance",
        "b_final_curing_cycle","b_shrinkage_correction","b_support_removal_time","b_load_bearing_test",
        "c_final_curing_cycle","c_lattice_shrinkage_correction","c_bonding_check_score","c_mass_check",
        "d_final_curing_cycle","d_elastic_recovery","d_edge_finishing","d_pad_adhesion",
        "e_final_curing_cycle","e_sterility_bake","e_micro_gap_final_measure","e_rotation_smoothness"
    ]

    # Targets
    targets = {
        "da_percentage": None,
        "mp_percentage": None,
        "sf_percentage": None,
        "ft_percentage": None,
        "ss_percentage": None,
    }

    X = df[feature_columns]

    # Train model for each target
    models = {}
    for target in targets.keys():
        models[target] = GradientBoostingRegressor().fit(X, df[target])

    # Prepare input values
    input_data = {col: clean_number(getattr(printing_object, col)) for col in feature_columns}
    input_df = pd.DataFrame([input_data])

    # Predict and save
    printing_object.da_percentage = round(models["da_percentage"].predict(input_df)[0], 2)
    printing_object.mp_percentage = round(models["mp_percentage"].predict(input_df)[0], 2)
    printing_object.sf_percentage = round(models["sf_percentage"].predict(input_df)[0], 2)
    printing_object.ft_percentage = round(models["ft_percentage"].predict(input_df)[0], 2)
    printing_object.ss_percentage = round(models["ss_percentage"].predict(input_df)[0], 2)

    printing_object.evaluation_scanned = True
    printing_object.rep = True
    printing_object.save()

    messages.success(request, f"{project_id} :: Evaluation Completed Successfully")
    return redirect("/evaluation_scan/")









# -------------------------------
# FILE VIEW
# -------------------------------






from django.shortcuts import render
import json

def evaluation_file(request):
    data = printing.objects.filter(evaluation_decrypt=True)

    project_ids = []
    da_list = []
    mp_list = []
    sf_list = []
    ft_list = []
    ss_list = []

    for obj in data:
        project_ids.append(obj.project_id)
        da_list.append(obj.da_percentage)
        mp_list.append(obj.mp_percentage)
        sf_list.append(obj.sf_percentage)
        ft_list.append(obj.ft_percentage)
        ss_list.append(obj.ss_percentage)

    context = {
        "project_ids": json.dumps(project_ids),
        "da_list": json.dumps(da_list),
        "mp_list": json.dumps(mp_list),
        "sf_list": json.dumps(sf_list),
        "ft_list": json.dumps(ft_list),
        "ss_list": json.dumps(ss_list),
    }

    return render(request, "evaluation/evaluation_file.html", context)







