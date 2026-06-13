# Create your models here.
from django.db import models

 

class inkbit(models.Model):

    # all modules register and login

    name = models.CharField(max_length=300, null=True)
    email = models.CharField(max_length=300, null=True)
    phone = models.CharField(max_length=300, null=True)
    department= models.CharField(max_length=300, null=True)


    #user_id and mail password generation

    emp_id= models.CharField(max_length=300, null=True)
    password=models.PositiveBigIntegerField(null=True)



    # admin approve and reject

    approve = models.BooleanField(default=False)
    reject = models.BooleanField(default=False)

    # login and logout

    login = models.BooleanField(default=False)
    logout = models.BooleanField(default=False)




class printing(models.Model):

    # ----------------------------------------------------------
    # PROJECT ID
    # ----------------------------------------------------------
    project_id = models.CharField(max_length=300, null=True)


    # ==========================================================
    # MODULE 1 — CONFIGURATION (Admin Inputs)
    # ==========================================================
    material_selection = models.CharField(max_length=300, null=True)
    project_description = models.CharField(max_length=300, null=True)
    expected_output_size = models.CharField(max_length=100, null=True)
    priority_level = models.CharField(max_length=100, null=True)
    

    
    # ==========================================================
    # MODULE 2 — INITIALIZATION (Printing Step 1) - per material A..E
    # ==========================================================

    # Encrypted Module 1
    encrypted_material_selection = models.TextField(null=True)
    encrypted_project_description = models.TextField(null=True)
    encrypted_expected_output_size = models.TextField(null=True)
    encrypted_priority_level = models.TextField(null=True)

    # Module 1 keys & flags
    initialization_decryption_key = models.CharField(max_length=200, null=True)
    initialization_get_key = models.BooleanField(default=False, null=True)
    initialization_decrypt = models.BooleanField(default=False, null=True)

    # Decrypted Module 1
    decrypted_material_selection = models.CharField(max_length=300, null=True)
    decrypted_project_description = models.CharField(max_length=300, null=True)
    decrypted_expected_output_size = models.CharField(max_length=100, null=True)
    decrypted_priority_level = models.CharField(max_length=100, null=True)
    
    
    
    # ---------- Material A: Robotic Hand ----------
    a_first_layer_thickness = models.FloatField(null=True)       # 0.2 mm
    a_nozzle_flow_rate = models.FloatField(null=True)            # 50 mm³/s
    a_curing_time_hard_resin = models.FloatField(null=True)      # 3.0 s
    a_adhesion_margin = models.FloatField(null=True)             # 99 %

    # ---------- Material B: Robot Leg ----------
    b_first_layer_thickness = models.FloatField(null=True)       # 0.25 mm
    b_nozzle_flow_rate = models.FloatField(null=True)            # 120 mm³/s
    b_bed_temperature = models.FloatField(null=True)             # 50 °C
    b_initial_joint_clearance = models.FloatField(null=True)     # 0.35 mm

    # ---------- Material C: Vibration-Absorbing Metamaterial ----------
    c_first_layer_thickness = models.FloatField(null=True)       # 0.2 mm
    c_porosity_fill_ratio = models.FloatField(null=True)         # 60 %
    c_nozzle_flow_rate = models.FloatField(null=True)            # 56 mm³/s
    c_lattice_spacing = models.FloatField(null=True)             # 2.5 mm

    # ---------- Material D: Flexible Robot Gripper ----------
    d_first_layer_thickness = models.FloatField(null=True)       # 0.18 mm
    d_nozzle_flow_rate = models.FloatField(null=True)            # 28.8 mm³/s
    d_elastic_cure_delay = models.FloatField(null=True)          # 4.0 s
    d_grip_pad_thickness = models.FloatField(null=True)          # 1.5 mm

    # ---------- Material E: Medical Prosthetic Joint ----------
    e_first_layer_thickness = models.FloatField(null=True)       # 0.22 mm
    e_nozzle_flow_rate = models.FloatField(null=True)            # 66 mm³/s
    e_sterility_pre_heat = models.FloatField(null=True)          # 45 °C
    e_joint_clearance = models.FloatField(null=True) 


    # ==========================================================
    # MODULE 3 — OPTIMIZATION (Printing Step 2) - per material A..E
    # ==========================================================
    

    
    encrypted_a_first_layer_thickness = models.TextField(null=True, blank=True)
    encrypted_a_nozzle_flow_rate = models.TextField(null=True, blank=True)
    encrypted_a_curing_time_hard_resin = models.TextField(null=True, blank=True)
    encrypted_a_adhesion_margin = models.TextField(null=True, blank=True)

    encrypted_b_first_layer_thickness = models.TextField(null=True, blank=True)
    encrypted_b_nozzle_flow_rate = models.TextField(null=True, blank=True)
    encrypted_b_bed_temperature = models.TextField(null=True, blank=True)
    encrypted_b_initial_joint_clearance = models.TextField(null=True, blank=True)

    encrypted_c_first_layer_thickness = models.TextField(null=True, blank=True)
    encrypted_c_porosity_fill_ratio = models.TextField(null=True, blank=True)
    encrypted_c_nozzle_flow_rate = models.TextField(null=True, blank=True)
    encrypted_c_lattice_spacing = models.TextField(null=True, blank=True)

    encrypted_d_first_layer_thickness = models.TextField(null=True, blank=True)
    encrypted_d_nozzle_flow_rate = models.TextField(null=True, blank=True)
    encrypted_d_elastic_cure_delay = models.TextField(null=True, blank=True)
    encrypted_d_grip_pad_thickness = models.TextField(null=True, blank=True)

    encrypted_e_first_layer_thickness = models.TextField(null=True, blank=True)
    encrypted_e_nozzle_flow_rate = models.TextField(null=True, blank=True)
    encrypted_e_sterility_pre_heat = models.TextField(null=True, blank=True)
    encrypted_e_joint_clearance = models.TextField(null=True, blank=True)


    # Module 2 key & flags
    
    optimization_decryption_key = models.CharField(max_length=200, null=True)
    optimization_get_key = models.BooleanField(default=False, null=True)
    optimization_decrypt = models.BooleanField(default=False, null=True)

   
    decrypted_a_first_layer_thickness = models.TextField(null=True, blank=True)
    decrypted_a_nozzle_flow_rate = models.TextField(null=True, blank=True)
    decrypted_a_curing_time_hard_resin = models.TextField(null=True, blank=True)
    decrypted_a_adhesion_margin = models.TextField(null=True, blank=True)

    decrypted_b_first_layer_thickness = models.TextField(null=True, blank=True)
    decrypted_b_nozzle_flow_rate = models.TextField(null=True, blank=True)
    decrypted_b_bed_temperature = models.TextField(null=True, blank=True)
    decrypted_b_initial_joint_clearance = models.TextField(null=True, blank=True)

    decrypted_c_first_layer_thickness = models.TextField(null=True, blank=True)
    decrypted_c_porosity_fill_ratio = models.TextField(null=True, blank=True)
    decrypted_c_nozzle_flow_rate = models.TextField(null=True, blank=True)
    decrypted_c_lattice_spacing = models.TextField(null=True, blank=True)

    decrypted_d_first_layer_thickness = models.TextField(null=True, blank=True)
    decrypted_d_nozzle_flow_rate = models.TextField(null=True, blank=True)
    decrypted_d_elastic_cure_delay = models.TextField(null=True, blank=True)
    decrypted_d_grip_pad_thickness = models.TextField(null=True, blank=True)

    decrypted_e_first_layer_thickness = models.TextField(null=True, blank=True)
    decrypted_e_nozzle_flow_rate = models.TextField(null=True, blank=True)
    decrypted_e_sterility_pre_heat = models.TextField(null=True, blank=True)
    decrypted_e_joint_clearance = models.TextField(null=True, blank=True)

    
    
  
   # ---------- Material A: Robotic Hand ----------
    a_layer_thickness_adjustment = models.TextField(null=True)     # -5 %
    a_camera_correction_offset = models.TextField(null=True)       # 0.03 mm
    a_material_switching_time = models.TextField(null=True)        # 2 s
    a_inter_layer_cooling_time = models.TextField(null=True)       # 1.5 s

    # ---------- Material B: Robot Leg ----------
    b_layer_thickness_adjustment = models.TextField(null=True)     # +2 %
    b_camera_correction_offset = models.TextField(null=True)       # 0.02 mm
    b_seam_compensation = models.TextField(null=True)              # 0.05 mm
    b_cooling_time = models.TextField(null=True)                   # 2.0 s

    # ---------- Material C: Vibration Metamaterial ----------
    c_layer_thickness_adjustment = models.TextField(null=True)     # +1 %
    c_camera_correction_offset = models.TextField(null=True)       # 0.04 mm
    c_lattice_orientation_correction = models.TextField(null=True) # 2 degree
    c_material_blend_ratio = models.TextField(null=True)  # "30% : 70%"

    # ---------- Material D: Flexible Gripper ----------
    d_layer_thickness_adjustment = models.TextField(null=True)     # -3 %
    d_camera_correction_offset = models.TextField(null=True)       # 0.035 mm
    d_soft_region_overlap = models.TextField(null=True)            # 0.2 mm
    d_hold_time_per_layer = models.TextField(null=True)            # 2.5 s

    # ---------- Material E: Prosthetic Joint ----------
    e_layer_thickness_adjustment = models.TextField(null=True)     # 0 %
    e_camera_correction_offset = models.TextField(null=True)       # 0.025 mm
    e_micro_gap_fill_flow = models.TextField(null=True)            # 5 mm³/s
    e_thermal_compensation = models.TextField(null=True)   
  
    
    
    # ==========================================================
    # MODULE 4 — FINALIZATION (Printing Step 3) - per material A..E
    # ==========================================================
    
    encrypted_a_layer_thickness_adjustment = models.TextField(null=True)     # -5 %
    encrypted_a_camera_correction_offset = models.TextField(null=True)       # 0.03 mm
    encrypted_a_material_switching_time = models.TextField(null=True)        # 2 s
    encrypted_a_inter_layer_cooling_time = models.TextField(null=True) 

    
    encrypted_b_layer_thickness_adjustment = models.TextField(null=True)
    encrypted_b_camera_correction_offset = models.TextField(null=True)
    encrypted_b_seam_compensation = models.TextField(null=True)
    encrypted_b_cooling_time = models.TextField(null=True)

    encrypted_c_layer_thickness_adjustment = models.TextField(null=True)
    encrypted_c_camera_correction_offset = models.TextField(null=True)
    encrypted_c_lattice_orientation_correction = models.TextField(null=True)
    encrypted_c_material_blend_ratio = models.TextField(null=True)

    encrypted_d_layer_thickness_adjustment = models.TextField(null=True)
    encrypted_d_camera_correction_offset = models.TextField(null=True)
    encrypted_d_soft_region_overlap = models.TextField(null=True)
    encrypted_d_hold_time_per_layer = models.TextField(null=True)

    encrypted_e_layer_thickness_adjustment = models.TextField(null=True)
    encrypted_e_camera_correction_offset = models.TextField(null=True)
    encrypted_e_micro_gap_fill_flow = models.TextField(null=True)
    encrypted_e_thermal_compensation = models.TextField(null=True)



    # Module 3 key & flags
    finalization_decryption_key = models.CharField(max_length=200, null=True)
    finalization_get_key = models.BooleanField(default=False, null=True)
    finalization_decrypt = models.BooleanField(default=False, null=True)

    
    decrypted_a_layer_thickness_adjustment = models.TextField(null=True)
    decrypted_a_camera_correction_offset = models.TextField(null=True)
    decrypted_a_material_switching_time = models.TextField(null=True)
    decrypted_a_inter_layer_cooling_time = models.TextField(null=True)

    decrypted_b_layer_thickness_adjustment = models.TextField(null=True)
    decrypted_b_camera_correction_offset = models.TextField(null=True)
    decrypted_b_seam_compensation = models.TextField(null=True)
    decrypted_b_cooling_time = models.TextField(null=True)

    decrypted_c_layer_thickness_adjustment = models.TextField(null=True)
    decrypted_c_camera_correction_offset = models.TextField(null=True)
    decrypted_c_lattice_orientation_correction = models.TextField(null=True)
    decrypted_c_material_blend_ratio = models.TextField(null=True)

    decrypted_d_layer_thickness_adjustment = models.TextField(null=True)
    decrypted_d_camera_correction_offset = models.TextField(null=True)
    decrypted_d_soft_region_overlap = models.TextField(null=True)
    decrypted_d_hold_time_per_layer = models.TextField(null=True)

    decrypted_e_layer_thickness_adjustment = models.TextField(null=True)
    decrypted_e_camera_correction_offset = models.TextField(null=True)
    decrypted_e_micro_gap_fill_flow = models.TextField(null=True)
    decrypted_e_thermal_compensation = models.TextField(null=True)

    
    
    
    # ---------------- Material A (Robotic Hand) ----------------
    a_final_curing_cycle = models.TextField(null=True)             # 3.9 s
    a_shrinkage_correction = models.TextField(null=True)           # 0.5 mm
    a_surface_smoothing_passes = models.TextField(null=True)     # 2
    a_fit_tolerance = models.TextField(max_length=50, null=True)    # ±0.1 mm

    # ---------------- Material B (Robot Leg) ----------------
    b_final_curing_cycle = models.TextField(null=True)             # 3.0 s
    b_shrinkage_correction = models.TextField(null=True)           # 0.96 mm
    b_support_removal_time = models.TextField(null=True)           # 30 s
    b_load_bearing_test = models.TextField(null=True)              # 220 N

    # ---------------- Material C (Vibration Metamaterial) ----------------
    c_final_curing_cycle = models.TextField(null=True)             # 4.0 s
    c_lattice_shrinkage_correction = models.TextField(null=True)   # 0.03 mm
    c_bonding_check_score = models.TextField(null=True)          # 85
    c_mass_check = models.TextField(null=True)                     # 15.2 g

    # ---------------- Material D (Flexible Gripper) ----------------
    d_final_curing_cycle = models.TextField(null=True)             # 5.0 s
    d_elastic_recovery = models.TextField(null=True)               # 95%
    d_edge_finishing = models.TextField(null=True)               # 1 pass
    d_pad_adhesion = models.TextField(null=True)                   # 12 N

    # ---------------- Material E (Prosthetic Joint) ----------------
    e_final_curing_cycle = models.TextField(null=True)             # 3.5 s
    e_sterility_bake = models.TextField(max_length=100, null=True)  # "50°C / 10 min"
    e_micro_gap_final_measure = models.TextField(null=True)        # 0.03 mm
    e_rotation_smoothness = models.TextField(null=True) 

    # ==========================================================
    # MODULE 5 — EVALUATION (Quality Testing) - common tests
    # ==========================================================
   
    
    encrypted_a_final_curing_cycle = models.TextField(null=True)
    encrypted_a_shrinkage_correction = models.TextField(null=True)
    encrypted_a_surface_smoothing_passes = models.TextField(null=True)
    encrypted_a_fit_tolerance = models.TextField(null=True)

    encrypted_b_final_curing_cycle = models.TextField(null=True)
    encrypted_b_shrinkage_correction = models.TextField(null=True)
    encrypted_b_support_removal_time = models.TextField(null=True)
    encrypted_b_load_bearing_test = models.TextField(null=True)

    encrypted_c_final_curing_cycle = models.TextField(null=True)
    encrypted_c_lattice_shrinkage_correction = models.TextField(null=True)
    encrypted_c_bonding_check_score = models.TextField(null=True)
    encrypted_c_mass_check = models.TextField(null=True)

    encrypted_d_final_curing_cycle = models.TextField(null=True)
    encrypted_d_elastic_recovery = models.TextField(null=True)
    encrypted_d_edge_finishing = models.TextField(null=True)
    encrypted_d_pad_adhesion = models.TextField(null=True)

    encrypted_e_final_curing_cycle = models.TextField(null=True)
    encrypted_e_sterility_bake = models.TextField(null=True)
    encrypted_e_micro_gap_final_measure = models.TextField(null=True)
    encrypted_e_rotation_smoothness = models.TextField(null=True)

    
    # Module 4 key & flags
    evaluation_decryption_key = models.CharField(max_length=200, null=True)
    evaluation_get_key = models.BooleanField(default=False, null=True)
    evaluation_decrypt = models.BooleanField(default=False, null=True)


    
    decrypted_a_final_curing_cycle = models.TextField(null=True)
    decrypted_a_shrinkage_correction = models.TextField(null=True)
    decrypted_a_surface_smoothing_passes = models.TextField(null=True)
    decrypted_a_fit_tolerance = models.TextField(null=True)

    decrypted_b_final_curing_cycle = models.TextField(null=True)
    decrypted_b_shrinkage_correction = models.TextField(null=True)
    decrypted_b_support_removal_time = models.TextField(null=True)
    decrypted_b_load_bearing_test = models.TextField(null=True)

    decrypted_c_final_curing_cycle = models.TextField(null=True)
    decrypted_c_lattice_shrinkage_correction = models.TextField(null=True)
    decrypted_c_bonding_check_score = models.TextField(null=True)
    decrypted_c_mass_check = models.TextField(null=True)

    decrypted_d_final_curing_cycle = models.TextField(null=True)
    decrypted_d_elastic_recovery = models.TextField(null=True)
    decrypted_d_edge_finishing = models.TextField(null=True)
    decrypted_d_pad_adhesion = models.TextField(null=True)

    decrypted_e_final_curing_cycle = models.TextField(null=True)
    decrypted_e_sterility_bake = models.TextField(null=True)
    decrypted_e_micro_gap_final_measure = models.TextField(null=True)
    decrypted_e_rotation_smoothness = models.TextField(null=True)

    da_percentage = models.TextField(null=True)
    mp_percentage = models.TextField(null=True)
    sf_percentage = models.TextField(null=True)
    ft_percentage = models.TextField(null=True)
    ss_percentage = models.TextField(null=True)

    final_quality_percentage = models.TextField(null=True)



    # ==========================================================
    # SCAN FLAGS, STATUS & REPORT
    # ==========================================================
    
    initialization_scanned = models.BooleanField(default=False)
    optimization_scanned = models.BooleanField(default=False)
    finalization_scanned = models.BooleanField(default=False)
    evaluation_scanned = models.BooleanField(default=False)

    status = models.CharField(default="Pending", null=True, max_length=300)

    rep = models.BooleanField(default=False)
    freport = models.FileField(null=True, upload_to="3D_Printing_Reports/")


