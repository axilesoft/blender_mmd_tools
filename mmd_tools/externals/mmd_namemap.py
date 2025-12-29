import bpy

# This takes PMX output from Crowbar
# New BIP
finger_dict = {
    "右小指１": ["cf_J_Hand_Little01_R", "mixamorig:RightHandPinky1", "ValveBiped.Bip01_R_Finger4", "bip_pinky_0_R", "SK_R_Pinky01", "RightHandPinky1"],
    "右小指２": ["cf_J_Hand_Little02_R", "mixamorig:RightHandPinky2", "ValveBiped.Bip01_R_Finger41", "bip_pinky_1_R", "SK_R_Pinky02", "RightHandPinky2"],
    "右小指３": ["cf_J_Hand_Little03_R", "mixamorig:RightHandPinky3", "ValveBiped.Bip01_R_Finger42", "bip_pinky_2_R", "SK_R_Pinky03", "RightHandPinky3"],
    "右薬指１": ["cf_J_Hand_Ring01_R", "mixamorig:RightHandRing1", "ValveBiped.Bip01_R_Finger3", "bip_ring_0_R", "SK_R_Ring01", "RightHandRing1"],
    "右薬指２": ["cf_J_Hand_Ring02_R", "mixamorig:RightHandRing2", "ValveBiped.Bip01_R_Finger31", "bip_ring_1_R", "SK_R_Ring02", "RightHandRing2"],
    "右薬指３": ["cf_J_Hand_Ring03_R", "mixamorig:RightHandRing3", "ValveBiped.Bip01_R_Finger32", "bip_ring_2_R", "SK_R_Ring03", "RightHandRing3"],
    "右中指１": ["cf_J_Hand_Middle01_R", "mixamorig:RightHandMiddle1", "ValveBiped.Bip01_R_Finger2", "bip_middle_0_R", "SK_R_Middle01", "RightHandMiddle1"],
    "右中指２": ["cf_J_Hand_Middle02_R", "mixamorig:RightHandMiddle2", "ValveBiped.Bip01_R_Finger21", "bip_middle_1_R", "SK_R_Middle02", "RightHandMiddle2"],
    "右中指３": ["cf_J_Hand_Middle03_R", "mixamorig:RightHandMiddle3", "ValveBiped.Bip01_R_Finger22", "bip_middle_2_R", "SK_R_Middle03", "RightHandMiddle3"],
    "右人指１": ["cf_J_Hand_Index01_R", "mixamorig:RightHandIndex1", "ValveBiped.Bip01_R_Finger1", "bip_index_0_R", "SK_R_Index01", "RightHandIndex1"],
    "右人指２": ["cf_J_Hand_Index02_R", "mixamorig:RightHandIndex2", "ValveBiped.Bip01_R_Finger11", "bip_index_1_R", "SK_R_Index02", "RightHandIndex2"],
    "右人指３": ["cf_J_Hand_Index03_R", "mixamorig:RightHandIndex3", "ValveBiped.Bip01_R_Finger12", "bip_index_2_R", "SK_R_Index03", "RightHandIndex3"],
    "右親指０": ["cf_J_Hand_Thumb01_R", "mixamorig:RightHandThumb1", "ValveBiped.Bip01_R_Finger0", "bip_thumb_0_R", "SK_R_Thumb01", "RightHandThumb1"],
    "右親指１": ["cf_J_Hand_Thumb02_R", "mixamorig:RightHandThumb2", "ValveBiped.Bip01_R_Finger01", "bip_thumb_1_R", "SK_R_Thumb02", "RightHandThumb2"],
    "右親指２": ["cf_J_Hand_Thumb03_R", "mixamorig:RightHandThumb3", "ValveBiped.Bip01_R_Finger02", "bip_thumb_2_R", "SK_R_Thumb03", "RightHandThumb3"],  # no bone for the second joint here but anyway
    
    "左小指１": ["cf_J_Hand_Little01_L", "mixamorig:LeftHandPinky1", "ValveBiped.Bip01_L_Finger4", "bip_pinky_0_L", "SK_L_Pinky01", "LeftHandPinky1"],
    "左小指２": ["cf_J_Hand_Little02_L", "mixamorig:LeftHandPinky2", "ValveBiped.Bip01_L_Finger41", "bip_pinky_1_L", "SK_L_Pinky02", "LeftHandPinky2"],
    "左小指３": ["cf_J_Hand_Little03_L", "mixamorig:LeftHandPinky3", "ValveBiped.Bip01_L_Finger42", "bip_pinky_2_L", "SK_L_Pinky03", "LeftHandPinky3"],
    "左薬指１": ["cf_J_Hand_Ring01_L", "mixamorig:LeftHandRing1", "ValveBiped.Bip01_L_Finger3", "bip_ring_0_L", "SK_L_Ring01", "LeftHandRing1"],
    "左薬指２": ["cf_J_Hand_Ring02_L", "mixamorig:LeftHandRing2", "ValveBiped.Bip01_L_Finger31", "bip_ring_1_L", "SK_L_Ring02", "LeftHandRing2"],
    "左薬指３": ["cf_J_Hand_Ring03_L", "mixamorig:LeftHandRing3", "ValveBiped.Bip01_L_Finger32", "bip_ring_2_L", "SK_L_Ring03", "LeftHandRing3"],
    "左中指１": ["cf_J_Hand_Middle01_L", "mixamorig:LeftHandMiddle1", "ValveBiped.Bip01_L_Finger2", "bip_middle_0_L", "SK_L_Middle01", "LeftHandMiddle1"],
    "左中指２": ["cf_J_Hand_Middle02_L", "mixamorig:LeftHandMiddle2", "ValveBiped.Bip01_L_Finger21", "bip_middle_1_L", "SK_L_Middle02", "LeftHandMiddle2"],
    "左中指３": ["cf_J_Hand_Middle03_L", "mixamorig:LeftHandMiddle3", "ValveBiped.Bip01_L_Finger22", "bip_middle_2_L", "SK_L_Middle03", "LeftHandMiddle3"],
    "左人指１": ["cf_J_Hand_Index01_L", "mixamorig:LeftHandIndex1", "ValveBiped.Bip01_L_Finger1", "bip_index_0_L", "SK_L_Index01", "LeftHandIndex1"],
    "左人指２": ["cf_J_Hand_Index02_L", "mixamorig:LeftHandIndex2", "ValveBiped.Bip01_L_Finger11", "bip_index_1_L", "SK_L_Index02", "LeftHandIndex2"],
    "左人指３": ["cf_J_Hand_Index03_L", "mixamorig:LeftHandIndex3", "ValveBiped.Bip01_L_Finger12", "bip_index_2_L", "SK_L_Index03", "LeftHandIndex3"],
    "左親指０": ["cf_J_Hand_Thumb01_L", "mixamorig:LeftHandThumb1", "ValveBiped.Bip01_L_Finger0", "bip_thumb_0_L", "SK_L_Thumb01", "LeftHandThumb1"],
    "左親指１": ["cf_J_Hand_Thumb02_L", "mixamorig:LeftHandThumb2", "ValveBiped.Bip01_L_Finger01", "bip_thumb_1_L", "SK_L_Thumb02", "LeftHandThumb2"],
    "左親指２": ["cf_J_Hand_Thumb03_L", "mixamorig:LeftHandThumb3", "ValveBiped.Bip01_L_Finger02", "bip_thumb_2_L", "SK_L_Thumb03", "LeftHandThumb3"]
}

arm_dict = {
    "右肩": ["cf_s_shoulder02_R", "cf_J_Shoulder02_s_R", "mixamorig:RightShoulder", "ValveBiped.Bip01_R_Clavicle", "bip_collar_R", "SK_R_Shoulder", "cf_d_shoulder_R", "cf_j_shoulder_R", "cf_s_shoulder02_R", "a_n_shoulder_R", "k_f_shoulderR_00", "k_f_shoulderR_01", "k_f_shoulderR_02", "k_f_shoulderR_03", "cf_hit_shoulder_R", "RightShoulder"],
    "右腕": ["cf_s_arm01_R", "cf_s_arm02_R", "cf_s_arm03_R", "cf_J_ArmUp01_s_R", "mixamorig:RightArm", "ValveBiped.Bip01_R_UpperArm", "bip_upperArm_R", "RF_R_ArmNoTwist", "RF_R_Arm_00", "RF_R_Arm_01", "SK_R_Arm", "cf_d_arm01_R", "cf_s_arm01_R", "cf_d_arm02_R", "cf_s_arm02_R", "a_n_arm_R", "k_f_armupR_00", "k_f_armupR_01", "k_f_armupR_02", "k_f_armupR_03", "KK_Colliders_cf_s_arm02_R", "cf_d_arm03_R", "cf_s_arm03_R", "cf_hit_arm_R", "RightArm"],
    "右ひじ": ["cf_s_forearm01_R", "cf_s_wrist_R", "cf_s_forearm02_R", "cf_J_ArmLow01_s_R", "mixamorig:RightForeArm", "ValveBiped.Bip01_R_Forearm", "bip_lowerArm_R", "SK_R_ForeArm", "RF_R_ForeArm_00", "RF_R_ForeArm_01", "cf_d_forearm02_R", "cf_s_forearm02_R", "cf_hit_wrist_R", "KK_Colliders_cf_s_forearm02_R", "cf_d_wrist_R", "cf_s_wrist_R", "cf_s_wrist_R", "a_n_wrist_R", "cf_d_hand_R", "cf_s_forearm01_R", "RightForeArm"],
    "右手首": ["cf_s_hand_R", "cf_d_hand_R", "cf_J_Hand_s_R", "mixamorig:RightHand", "ValveBiped.Bip01_R_Hand", "bip_hand_R", "SK_R_Hand", "cf_s_hand_R", "a_n_hand_R", "RightHand"],
    
    "左肩": ["cf_s_shoulder02_L", "cf_J_Shoulder02_s_L", "mixamorig:LeftShoulder", "ValveBiped.Bip01_L_Clavicle", "bip_collar_L", "SK_L_Shoulder", "cf_d_shoulder_L", "cf_j_shoulder_L", "cf_s_shoulder02_L", "a_n_shoulder_L", "k_f_shoulderL_00", "k_f_shoulderL_01", "k_f_shoulderL_02", "k_f_shoulderL_03", "cf_hit_shoulder_L", "LeftShoulder"],
    "左腕": ["cf_s_arm01_L", "cf_s_arm02_L", "cf_s_arm03_L", "cf_J_ArmUp01_s_L", "mixamorig:LeftArm", "ValveBiped.Bip01_L_UpperArm", "bip_upperArm_L", "RF_L_ArmNoTwist", "RF_L_Arm_00", "RF_L_Arm_01", "SK_L_Arm", "cf_d_arm01_L", "cf_s_arm01_L", "cf_d_arm02_L", "cf_s_arm02_L", "a_n_arm_L", "k_f_armupL_00", "k_f_armupL_01", "k_f_armupL_02", "k_f_armupL_03", "KK_Colliders_cf_s_arm02_L", "cf_d_arm03_L", "cf_s_arm03_L", "cf_hit_arm_L", "LeftArm"],
    "左ひじ": ["cf_s_forearm01_L", "cf_s_wrist_L", "cf_s_forearm02_L", "cf_J_ArmLow01_s_L", "mixamorig:LeftForeArm", "ValveBiped.Bip01_L_Forearm", "bip_lowerArm_L", "SK_L_ForeArm", "RF_L_ForeArm_00", "RF_L_ForeArm_01", "cf_d_forearm02_L", "cf_s_forearm02_L", "cf_hit_wrist_L", "KK_Colliders_cf_s_forearm02_L", "cf_d_wrist_L", "cf_s_wrist_L", "cf_s_wrist_L", "a_n_wrist_L", "cf_d_hand_L", "cf_s_forearm01_L", "LeftForeArm"],
    "左手首": ["cf_s_hand_L", "cf_d_hand_L", "cf_J_Hand_s_L", "mixamorig:LeftHand", "ValveBiped.Bip01_L_Hand", "bip_hand_L", "SK_L_Hand", "cf_s_hand_L", "a_n_hand_L", "LeftHand"]
}

leg_dict = {
    "右足D": ["cf_s_thigh01_R", "cf_s_thigh02_R", "cf_s_thigh03_R", "cf_J_LegUp01_s_R", "mixamorig:RightUpLeg", "ValveBiped.Bip01_R_Thigh", "bip_hip_R", "SK_R_UpLeg", "RF_R_UpLeg_00", "RF_R_UpLeg_01", "cf_d_thigh01_R", "cf_s_thigh01_R", "cf_hit_thigh01_R", "k_f_legupR_00", "k_f_legupR_01", "k_f_legupR_02", "k_f_legupR_03", "KK_Colliders_cf_s_thigh01_R", "KK_Colliders_cf_s_thigh01_R__2", "cf_d_thigh02_R", "cf_s_thigh02_R", "a_n_leg_R", "cf_hit_thigh02_R", "KK_Colliders_cf_s_thigh02_R", "cf_d_thigh03_R", "cf_s_thigh03_R", "RightUpLeg"],
    "右ひざD": ["cf_s_leg01_R", "cf_s_leg02_R", "cf_s_leg03_R", "cf_J_LegLow01_s_R", "mixamorig:RightLeg", "ValveBiped.Bip01_R_Calf", "bip_knee_R", "SK_R_Leg", "RF_R_Leg_00", "RF_R_Leg_01", "cf_d_kneeF_R", "k_f_legkneeR_00", "k_f_legkneeR_01", "k_f_legkneeR_02", "k_f_legkneeR_03", "cf_d_leg02_R", "cf_s_leg02_R", "cf_d_leg03_R", "cf_s_leg03_R", "a_n_ankle_R", "k_f_ancleR_00", "k_f_ancleR_01", "k_f_ancleR_02", "k_f_ancleR_03", "cf_j_leg03_R", "cf_s_leg01_R", "RightLeg"],
    "右足首D": ["cf_J_Foot02_R", "mixamorig:RightFoot", "ValveBiped.Bip01_R_Foot", "bip_foot_R", "SK_R_Foot", "RightFoot"],
    "右足先EX": ["cf_J_Toes01_R", "mixamorig:RightToeBase", "ValveBiped.Bip01_R_Toe0", "bip_toe_R", "SK_R_Toes", "RightToeBase"],
    "左足D": ["cf_J_LegUp01_s_L", "mixamorig:LeftUpLeg", "ValveBiped.Bip01_L_Thigh", "bip_hip_L", "SK_L_UpLeg", "RF_L_UpLeg_00", "RF_L_UpLeg_01", "cf_d_thigh01_L", "cf_s_thigh01_L", "cf_hit_thigh01_L", "k_f_legupL_00", "k_f_legupL_01", "k_f_legupL_02", "k_f_legupL_03", "KK_Colliders_cf_s_thigh01_L", "KK_Colliders_cf_s_thigh01_L__2", "cf_d_thigh02_L", "cf_s_thigh02_L", "a_n_leg_L", "cf_hit_thigh02_L", "KK_Colliders_cf_s_thigh02_L", "cf_d_thigh03_L", "cf_s_thigh03_L", "LeftUpLeg"],
    "左ひざD": ["cf_J_LegLow01_s_L", "mixamorig:LeftLeg", "ValveBiped.Bip01_L_Calf", "bip_knee_L", "SK_L_Leg", "RF_l_Leg_00", "RF_L_Leg_01", "cf_d_kneeF_L", "k_f_legkneeL_00", "k_f_legkneeL_01", "k_f_legkneeL_02", "k_f_legkneeL_03", "cf_d_leg02_L", "cf_s_leg02_L", "cf_d_leg03_L", "cf_s_leg03_L", "a_n_ankle_L", "k_f_ancleL_00", "k_f_ancleL_01", "k_f_ancleL_02", "k_f_ancleL_03", "cf_j_leg03_L", "cf_s_leg01_L", "LeftLeg"],
    "左足首D": ["cf_J_Foot02_L", "mixamorig:LeftFoot", "ValveBiped.Bip01_L_Foot", "bip_foot_L", "SK_L_Foot", "LeftFoot"],
    "左足先EX": ["cf_J_Toes01_L", "mixamorig:LeftToeBase", "ValveBiped.Bip01_L_Toe0", "bip_toe_L", "SK_L_Toes", "LeftToeBase"]
}

body_dict = {
    # these lists are longer than usual because those bones are split up and we'll merge them later on
    "下半身": ["cf_s_waist02", "cf_J_Kosi01_s", "mixamorig:Hips", "ValveBiped.Bip01_Pelvis", "bip_pelvis", "ValveBiped.Bip01_Spine", "bip_spine_0", "SK_Hips", "cf_s_waist02", "Hips"],
    "上半身": ["cf_s_waist01", "mixamorig:Spine", "ValveBiped.Bip01_Spine1", "bip_spine_1", "SK_Spine01", "cf_s_waist01", "a_n_waist", "a_n_waist_b", "a_n_waist_f", "a_n_waist_L", "a_n_waist_R", "cf_s_spine01", "k_f_spine01_00", "k_f_spine01_01", "k_f_spine01_02", "k_f_spine01_03", "cf_J_Spine01_s", "Spine"],
    "上半身3": ["mixamorig:Spine1","ValveBiped.Bip01_Spine2", "bip_spine_2", "SK_Spine02", "cf_s_spine02", "k_f_spine02_00", "k_f_spine02_01", "k_f_spine02_02", "k_f_spine02_03", "cf_hit_spine02", "cf_J_Spine02_s", "Spine1"],
    "上半身2": ["mixamorig:Spine2", "cf_s_spine03", "k_f_spine03_00", "cf_hit_spine03", "k_f_spine03_01", "k_f_spine03_02", "k_f_spine03_03", "cf_hit_spine03_2","cf_J_Spine03_s", "Spine2"],
    "首": ["mixamorig:Neck", "ValveBiped.Bip01_Spine4", "bip_spine_3", "ValveBiped.Bip01_Neck1", "bip_neck", "SK_Neck", "cf_s_neck", "a_n_neck", "cf_J_Neck_s", "Neck"],
    "頭": ["mixamorig:Head", "ValveBiped.Bip01_Head1", "bip_head", "SK_Head", "cf_s_head", "cf_J_Head_s", "Head"]
}
# ... existing imports ...

finger_dict = {
    # Right hand fingers
    "右小指１": ["CC_Base_R_Pinky1"] + finger_dict["右小指１"],
    "右小指２": ["CC_Base_R_Pinky2"] + finger_dict["右小指２"],
    "右小指３": ["CC_Base_R_Pinky3"] + finger_dict["右小指３"],
    "右薬指１": ["CC_Base_R_Ring1"] + finger_dict["右薬指１"],
    "右薬指２": ["CC_Base_R_Ring2"] + finger_dict["右薬指２"],
    "右薬指３": ["CC_Base_R_Ring3"] + finger_dict["右薬指３"],
    "右中指１": ["CC_Base_R_Mid1"] + finger_dict["右中指１"],
    "右中指２": ["CC_Base_R_Mid2"] + finger_dict["右中指２"],
    "右中指３": ["CC_Base_R_Mid3"] + finger_dict["右中指３"],
    "右人指１": ["CC_Base_R_Index1"] + finger_dict["右人指１"],
    "右人指２": ["CC_Base_R_Index2"] + finger_dict["右人指２"],
    "右人指３": ["CC_Base_R_Index3"] + finger_dict["右人指３"],
    "右親指０": ["CC_Base_R_Thumb1"] + finger_dict["右親指０"],
    "右親指１": ["CC_Base_R_Thumb2"] + finger_dict["右親指１"],
    "右親指２": ["CC_Base_R_Thumb3"] + finger_dict["右親指２"],

    # Left hand fingers
    "左小指１": ["CC_Base_L_Pinky1"] + finger_dict["左小指１"],
    "左小指２": ["CC_Base_L_Pinky2"] + finger_dict["左小指２"],
    "左小指３": ["CC_Base_L_Pinky3"] + finger_dict["左小指３"],
    "左薬指１": ["CC_Base_L_Ring1"] + finger_dict["左薬指１"],
    "左薬指２": ["CC_Base_L_Ring2"] + finger_dict["左薬指２"],
    "左薬指３": ["CC_Base_L_Ring3"] + finger_dict["左薬指３"],
    "左中指１": ["CC_Base_L_Mid1"] + finger_dict["左中指１"],
    "左中指２": ["CC_Base_L_Mid2"] + finger_dict["左中指２"],
    "左中指３": ["CC_Base_L_Mid3"] + finger_dict["左中指３"],
    "左人指１": ["CC_Base_L_Index1"] + finger_dict["左人指１"],
    "左人指２": ["CC_Base_L_Index2"] + finger_dict["左人指２"],
    "左人指３": ["CC_Base_L_Index3"] + finger_dict["左人指３"],
    "左親指０": ["CC_Base_L_Thumb1"] + finger_dict["左親指０"],
    "左親指１": ["CC_Base_L_Thumb2"] + finger_dict["左親指１"],
    "左親指２": ["CC_Base_L_Thumb3"] + finger_dict["左親指２"],
}

arm_dict = {
    "右肩": ["CC_Base_R_Clavicle"] + arm_dict["右肩"],
    "右腕": ["CC_Base_R_Upperarm", "CC_Base_R_UpperarmTwist01", "CC_Base_R_UpperarmTwist02"] + arm_dict["右腕"],
    "右ひじ": ["CC_Base_R_Forearm", "CC_Base_R_ForearmTwist01", "CC_Base_R_ElbowShareBone"] + arm_dict["右ひじ"],
    "右手首": ["CC_Base_R_Hand"] + arm_dict["右手首"],
    
    "左肩": ["CC_Base_L_Clavicle"] + arm_dict["左肩"],
    "左腕": ["CC_Base_L_Upperarm", "CC_Base_L_UpperarmTwist01", "CC_Base_L_UpperarmTwist02"] + arm_dict["左腕"],
    "左ひじ": ["CC_Base_L_Forearm", "CC_Base_L_ForearmTwist01", "CC_Base_L_ElbowShareBone"] + arm_dict["左ひじ"],
    "左手首": ["CC_Base_L_Hand"] + arm_dict["左手首"],
}

leg_dict = {
    "右足D": ["CC_Base_R_Thigh"] + leg_dict["右足D"],
    "右ひざD": ["CC_Base_R_Calf", "CC_Base_R_CalfTwist01", "CC_Base_R_KneeShareBone"] + leg_dict["右ひざD"],
    "右足首D": ["CC_Base_R_Foot"] + leg_dict["右足首D"],
    "右足先EX": ["CC_Base_R_ToeBase"] + leg_dict["右足先EX"],
    
    "左足D": ["CC_Base_L_Thigh"] + leg_dict["左足D"],
    "左ひざD": ["CC_Base_L_Calf", "CC_Base_L_CalfTwist01", "CC_Base_L_KneeShareBone"] + leg_dict["左ひざD"],
    "左足首D": ["CC_Base_L_Foot"] + leg_dict["左足首D"],
    "左足先EX": ["CC_Base_L_ToeBase"] + leg_dict["左足先EX"],
}

body_dict = {
    "下半身": ["CC_Base_Hip", "CC_Base_Pelvis"] + body_dict["下半身"],
    "上半身": ["CC_Base_Waist"] + body_dict["上半身"],
    "上半身3": ["CC_Base_Spine01"] + body_dict["上半身2"],
    "上半身2": ["CC_Base_Spine02"] + body_dict["上半身3"],
    "首": ["CC_Base_NeckTwist01", "CC_Base_NeckTwist02"] + body_dict["首"],
    "頭": ["CC_Base_Head", "CC_Base_FacialBone"] + body_dict["頭"],
}
def rename_bones(report_func=None):
    """
    重命名骨骼函数
    
    Args:
        report_func: 可选的报告函数，用于输出信息。如果为None，则使用print函数。
    """
    # 使用提供的报告函数或默认的print函数
    report = report_func if report_func else lambda msg, type='INFO': print(msg)
    
    # Get the active armature
    armature = bpy.context.active_object
    if armature.type != 'ARMATURE':
        report("请选择一个骨架！", 'ERROR')
        return

    report(f"开始处理骨架: {armature.name}")
    
    # Combine all dictionaries
    all_mappings = {}
    for d in [finger_dict, arm_dict, leg_dict, body_dict]:
        all_mappings.update(d)
    
    report(f"加载了 {len(all_mappings)} 个映射规则")
    
    # Switch to edit mode to access bones
    bpy.ops.object.mode_set(mode='EDIT')
    
    # Get all bones
    bones = list(armature.data.edit_bones)
    report(f"找到 {len(bones)} 个骨骼需要处理")
    
    renamed_count = 0
    unmatched_bones = []
    
    # For each bone in the armature
    for bone in bones:
        original_name = bone.name
        renamed = False
        
        # Check each mapping
        for japanese_name, possible_names in all_mappings.items():
            # If the bone name matches any of the possible names
            if bone.name in possible_names:
                # Rename the bone to the Japanese name
                bone.name = japanese_name
                report(f"重命名: {original_name} -> {japanese_name}")
                renamed_count += 1
                renamed = True
                break
        
        if not renamed:
            unmatched_bones.append(original_name)
            report(f"未匹配: {original_name}")

    # Switch back to object mode
    bpy.ops.object.mode_set(mode='OBJECT')
    
    # Print summary
    report("\n=== 骨骼重命名完成 ===")
    report(f"总骨骼数: {len(bones)}")
    report(f"重命名数: {renamed_count}")
    report(f"未匹配数: {len(unmatched_bones)}")
    
    if unmatched_bones:
        report("\n未匹配的骨骼:")
        for bone_name in unmatched_bones:
            report(f"  - {bone_name}")
    else:
        report("所有骨骼都已成功匹配并重命名！")
    
    report("=== 处理完成 ===")
    
    return renamed_count, len(unmatched_bones)

# Run the function
if __name__ == "__main__":
    bpy.ops.wm.console_toggle()
    rename_bones()
