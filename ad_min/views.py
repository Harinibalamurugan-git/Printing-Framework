from django.contrib import messages
from django.shortcuts import render,redirect
from ad_min.models import inkbit,printing
from django.core.mail import send_mail
import random

# Create your views here.

# homepage.......

def home(request):
    return render(request,'homepage/homepage.html')

# admin login & logout

def adminlogin(request):
    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password']

        valid_ids = ["admin@gmail.com", "ADMIN@GMAIL.COM"]
        valid_passwords = ["admin", "ADMIN"]

        if email in valid_ids and password in valid_passwords:
            messages.info(request, "Admin Login Successful")
            return redirect("/adminhome/")
        else:
            messages.error(request, "wrong credentials")
            return render(request, 'ad_min/admin_login.html')

    return render(request, 'ad_min/admin_login.html')


def adminlogout(request):
    messages.info(request, 'Admin Logout Successful')
    return redirect('/')

# admin home...............

def adminhome(request):
    return render(request, 'ad_min/admin_home.html')

# admin requirements

def requirements(request):
    if request.method == 'POST':

        # -------------------------------
        # Get Admin Form Inputs
        # -------------------------------
        material_selection = request.POST.get('material_selection')
        project_description = request.POST.get('project_description')
        expected_output_size = request.POST.get('expected_output_size')
        priority_level = request.POST.get('priority_level')

        # -------------------------------
        # Auto-generate Project ID
        # -------------------------------
        p = random.randint(1000, 9999)
        project_id = f"Project:{p}"

        # -------------------------------
        # Save Data to Model
        # -------------------------------
        printing.objects.create(
            project_id = project_id,
            material_selection = material_selection,
            project_description = project_description,
            expected_output_size = expected_output_size,
            priority_level = priority_level
        )

        # -------------------------------
        # Success Message & Redirect
        # -------------------------------
        messages.success(request, f"{project_id} :: Requirements Uploaded successfully.")
        return redirect('/adminhome/')

    # -------------------------------
    # GET Request → Show Requirements Form
    # -------------------------------
    return render(request, 'ad_min/requirements.html')










# #  approve & reject..........

import random
def approve(request,id):
    data=inkbit.objects.get(id=id)
    password=random.randint(1000,9999)
    print(password)
    data.password=password
    data.emp_id=f"SG:{password}"
    data.save()

    send_mail(
        '{0}:Username and Password'.format(data.department),
        'Hello {0},\n Your {1} profile has been Approved.\n Your Username is "{2}" and Password is "{3}".\n Make sure you use this Username and Password while your logging in to the portal of {1}.\n Thank You '.format(
            data.name,data.department, data.email,data.password),
        'anvi.aadiv@gmail.com',[data.email],  # the mail which is from user registration.
        fail_silently=False,
    )

    data.approve=True
    data.reject=False
    data.save()
    messages.info(request,f"{data.emp_id} : {data.department} Approval Successful,Kindly check the registered email for the login credentials.")
    return redirect("/adminhome/")



def reject(request,id):
    data = inkbit.objects.get(id=id)
    data.approve=False
    data.reject=True
    data.save()

    subject = 'Client Rejection'
    plain_message = f"Hi {data.name},\nYour registration was rejected due to some reasons.try this later!"
    send_mail(subject, plain_message,'anvi.aadiv@gmail.com',[data.email], fail_silently=False)

    # data.delete()
    messages.info(request, "Rejection Mail Sent to Client")
    return redirect("/adminhome/")


# # approve & reject..........

# ================================
# Approve Functions
# ================================

def initializationapprove(request):
    data = inkbit.objects.filter(department='INITIALIZATION')
    return render(request, 'ad_min/initialization_approve.html', {'data': data})


def optimizationapprove(request):
    data = inkbit.objects.filter(department='OPTIMIZATION')
    return render(request, 'ad_min/optimization_approve.html', {'data': data})


def finalizationapprove(request):
    data = inkbit.objects.filter(department='FINALIZATION')
    return render(request, 'ad_min/finalization_approve.html', {'data': data})


def evaluationapprove(request):
    data = inkbit.objects.filter(department='EVALUATION')
    return render(request, 'ad_min/evaluation_approve.html', {'data': data})


# ================================
# Manage Reports
# ================================

from django.shortcuts import render
import json

def initializationmanage(request):
    data = printing.objects.all()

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

    return render(request, 'ad_min/initialization_manage.html', context)



def optimizationmanage(request):
    data = printing.objects.all()
    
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
    return render(request, 'ad_min/optimization_manage.html', context)


def finalizationmanage(request):
    data = printing.objects.all()
    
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
    
    return render(request, 'ad_min/finalization_manage.html', context)


def evaluationmanage(request):
    data = printing.objects.all()
    
    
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
    return render(request, 'ad_min/evaluation_manage.html', context)




# MANAGE STATUS

def managestatus(request):
    data = printing.objects.all()
    return render(request, "ad_min/manage_status.html", {'data': data})

from django.http import HttpResponse
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors




def final_report(request, project_id):
    
    # Fetch object
    try:
        data = printing.objects.get(project_id=project_id)
    except printing.DoesNotExist:
        messages.error(request, "Project not found")
        return redirect("/managestatus/")

    # Response
    response = HttpResponse(content_type="application/pdf")
    response["Content-Disposition"] = f"attachment; filename=FINAL_REPORT_{project_id}.pdf"

    # PDF Setup
    doc = SimpleDocTemplate(response, pagesize=A4)
    styles = getSampleStyleSheet()

    # Modern Title Style
    title_style = ParagraphStyle(
        name="MainTitle",
        parent=styles["Heading1"],
        alignment=TA_CENTER,
        fontSize=22,
        leading=28,
        textColor=colors.HexColor("#512da8"),
        spaceAfter=25,
        underlineWidth=1,
    )

    # Section Title Style
    section_title = ParagraphStyle(
        name="SectionTitle",
        parent=styles["Heading2"],
        alignment=TA_LEFT,
        fontSize=15,
        leading=20,
        textColor=colors.HexColor("#311b92"),
        backColor=colors.HexColor("#e8eaf6"),
        spaceBefore=15,
        spaceAfter=12,
        leftIndent=5,
        borderColor=colors.HexColor("#673ab7"),
        borderWidth=1,
        borderPadding=(6, 6, 6),
    )

    normal = ParagraphStyle(
        name="NormalLeft",
        parent=styles["Normal"],
        alignment=TA_LEFT,
        fontSize=11,
        leading=16
    )

    story = []

    # ---------------- TITLE ----------------
    report_title = (
        "Integrated Material-Adaptive Printing Framework for Producing High-Performance Mechanical Assemblies."
    )
    story.append(Paragraph(report_title.upper(), title_style))
    story.append(Spacer(1, 14))

    # Helper table function
    def beautiful_table(title, fields):
        story.append(Paragraph(title, section_title))

        table_data = [["Parameter", "Value"]]
        for label, value in fields:
            table_data.append([label, str(value)])

        table = Table(table_data, colWidths=[180, 300])

        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#512da8")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, 0), 12),

            ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#f3e5f5")),
            ("TEXTCOLOR", (0, 1), (-1, -1), colors.HexColor("#1a237e")),
            ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
            ("FONTSIZE", (0, 1), (-1, -1), 11),

            ("BOX", (0, 0), (-1, -1), 1.2, colors.HexColor("#4527a0")),
            ("GRID", (0, 0), (-1, -1), 0.6, colors.HexColor("#7e57c2")),

            ("LEFTPADDING", (0, 0), (-1, -1), 8),
            ("RIGHTPADDING", (0, 0), (-1, -1), 8),
            ("TOPPADDING", (0, 0), (-1, -1), 6),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6),

            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ]))

        story.append(KeepTogether([
            Spacer(1, 6),
            table,
            Spacer(1, 14)
        ]))

    material = data.material_selection

    # ----------------------------------------------------------
    # 1. INITIALIZATION (matches your initializationmanage view)
    # ----------------------------------------------------------
    init_fields = []

    if material == "Robotic Hand":
        init_fields = [
            ("First Layer Thickness (mm)", 0.2),
            ("Nozzle Flow Rate (mm³/s)", 50),
            ("Curing Time (s)", 3.0),
            ("Adhesion Margin (%)", 99),
        ]

    elif material == "Robot Leg":
        init_fields = [
            ("First Layer Thickness (mm)", 0.25),
            ("Nozzle Flow Rate (mm³/s)", 120),
            ("Bed Temperature (°C)", 50),
            ("Initial Joint Clearance (mm)", 0.35),
        ]

    elif material == "Vibration-Absorbing Metamaterial":
        init_fields = [
            ("First Layer Thickness (mm)", 0.2),
            ("Nozzle Flow Rate (mm³/s)", 56),
            ("Porosity Fill Ratio (%)", 60),
            ("Lattice Spacing (mm)", 2.5),
        ]

    elif material == "Flexible Robot Gripper":
        init_fields = [
            ("First Layer Thickness (mm)", 0.18),
            ("Nozzle Flow Rate (mm³/s)", 28.8),
            ("Elastic Cure Delay (s)", 4.0),
            ("Grip Pad Thickness (mm)", 1.5),
        ]

    elif material == "Medical Prosthetic Joint":
        init_fields = [
            ("First Layer Thickness (mm)", 0.22),
            ("Nozzle Flow Rate (mm³/s)", 66),
            ("Sterility Pre-Heat (°C)", 45),
            ("Joint Clearance (mm)", 0.23),
        ]

    beautiful_table("Initialization", init_fields)

    # ----------------------------------------------------------
    # 2. OPTIMIZATION
    # ----------------------------------------------------------
    opt_fields = []

    if material == "Robotic Hand":
        opt_fields = [
            ("Layer Thickness Adjustment (%)", data.a_layer_thickness_adjustment),
            ("Camera Offset (mm)", data.a_camera_correction_offset),
            ("Material Switching Time (s)", data.a_material_switching_time),
            ("Inter-Layer Cooling Time (s)", data.a_inter_layer_cooling_time),
        ]

    elif material == "Robot Leg":
        opt_fields = [
            ("Layer Thickness Adjustment (%)", data.b_layer_thickness_adjustment),
            ("Camera Correction Offset (mm)", data.b_camera_correction_offset),
            ("Seam Compensation (mm)", data.b_seam_compensation),
            ("Cooling Time (s)", data.b_cooling_time),
        ]

    elif material == "Vibration Metamaterial":
        opt_fields = [
            ("Layer Thickness Adjustment (%)", data.c_layer_thickness_adjustment),
            ("Camera Offset (mm)", data.c_camera_correction_offset),
            ("Lattice Orientation Correction (°)", data.c_lattice_orientation_correction),
            ("Material Blend Ratio", data.c_material_blend_ratio),
        ]

    elif material == "Flexible Robot Gripper":
        opt_fields = [
            ("Layer Thickness Adjustment (%)", data.d_layer_thickness_adjustment),
            ("Camera Offset (mm)", data.d_camera_correction_offset),
            ("Soft Region Overlap (mm)", data.d_soft_region_overlap),
            ("Hold Time per Layer (s)", data.d_hold_time_per_layer),
        ]

    elif material == "Medical Prosthetic Joint":
        opt_fields = [
            ("Layer Thickness Adjustment (%)", data.e_layer_thickness_adjustment),
            ("Camera Offset (mm)", data.e_camera_correction_offset),
            ("Micro-Gap Fill Flow (mm³/s)", data.e_micro_gap_fill_flow),
            ("Thermal Compensation (%)", data.e_thermal_compensation),
        ]

    beautiful_table("Optimization", opt_fields)

    # ----------------------------------------------------------
    # 3. FINALIZATION
    # ----------------------------------------------------------
    fin_fields = []

    if material == "Robotic Hand":
        fin_fields = [
            ("Final Curing Cycle (s)", data.a_final_curing_cycle),
            ("Shrinkage Correction (mm)", data.a_shrinkage_correction),
            ("Smoothing Passes", data.a_surface_smoothing_passes),
            ("Fit Tolerance", data.a_fit_tolerance),
        ]

    elif material == "Robot Leg":
        fin_fields = [
            ("Final Curing Cycle (s)", data.b_final_curing_cycle),
            ("Shrinkage Correction (mm)", data.b_shrinkage_correction),
            ("Support Removal Time (s)", data.b_support_removal_time),
            ("Load Bearing Test (N)", data.b_load_bearing_test),
        ]

    elif material == "Vibration Metamaterial":
        fin_fields = [
            ("Final Curing Cycle (s)", data.c_final_curing_cycle),
            ("Lattice Shrinkage Correction (mm)", data.c_lattice_shrinkage_correction),
            ("Bonding Check Score", data.c_bonding_check_score),
            ("Mass Check (g)", data.c_mass_check),
        ]

    elif material == "Flexible Robot Gripper":
        fin_fields = [
            ("Final Curing Cycle (s)", data.d_final_curing_cycle),
            ("Elastic Recovery (%)", data.d_elastic_recovery),
            ("Edge Finishing Passes", data.d_edge_finishing),
            ("Pad Adhesion (N)", data.d_pad_adhesion),
        ]

    elif material == "Medical Prosthetic Joint":
        fin_fields = [
            ("Final Curing Cycle (s)", data.e_final_curing_cycle),
            ("Sterility Bake", data.e_sterility_bake),
            ("Micro Gap Measure (mm)", data.e_micro_gap_final_measure),
            ("Rotation Smoothness (%)", data.e_rotation_smoothness),
        ]

    beautiful_table("Finalization", fin_fields)

    # ----------------------------------------------------------
    # 4. EVALUATION
    # ----------------------------------------------------------

    eval_fields = [
        ("DIMENSIONAL ACCURACY (%)", data.da_percentage),
        ("MATERIAL PROPERTY MATCH (%)", data.mp_percentage),
        ("SURFACE FINISH (%)", data.sf_percentage),
        ("FUNCTIONAL TESTING (%)", data.ft_percentage),
        ("STRUCTURAL STABILITY (%)", data.ss_percentage),
    ]

    beautiful_table("Evaluation", eval_fields)

    # Build PDF
    doc.build(story)

    # DB Update
    data.rep = False
    data.save()

    messages.success(request, f"{data.project_id} :: Final Report Generated Successfully ✅")
    return response








