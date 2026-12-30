# Copyright 2024 MMD Tools authors
# This file is part of MMD Tools.

import bpy

from ..core.model import FnModel

# Bone name mapping dictionaries
# Maps MMD Japanese bone names to various source format bone names

finger_dict = {
    # Right hand fingers
    "右小指１": ["CC_Base_R_Pinky1", "cf_J_Hand_Little01_R", "mixamorig:RightHandPinky1", "ValveBiped.Bip01_R_Finger4", "bip_pinky_0_R", "SK_R_Pinky01", "RightHandPinky1"],
    "右小指２": ["CC_Base_R_Pinky2", "cf_J_Hand_Little02_R", "mixamorig:RightHandPinky2", "ValveBiped.Bip01_R_Finger41", "bip_pinky_1_R", "SK_R_Pinky02", "RightHandPinky2"],
    "右小指３": ["CC_Base_R_Pinky3", "cf_J_Hand_Little03_R", "mixamorig:RightHandPinky3", "ValveBiped.Bip01_R_Finger42", "bip_pinky_2_R", "SK_R_Pinky03", "RightHandPinky3"],
    "右薬指１": ["CC_Base_R_Ring1", "cf_J_Hand_Ring01_R", "mixamorig:RightHandRing1", "ValveBiped.Bip01_R_Finger3", "bip_ring_0_R", "SK_R_Ring01", "RightHandRing1"],
    "右薬指２": ["CC_Base_R_Ring2", "cf_J_Hand_Ring02_R", "mixamorig:RightHandRing2", "ValveBiped.Bip01_R_Finger31", "bip_ring_1_R", "SK_R_Ring02", "RightHandRing2"],
    "右薬指３": ["CC_Base_R_Ring3", "cf_J_Hand_Ring03_R", "mixamorig:RightHandRing3", "ValveBiped.Bip01_R_Finger32", "bip_ring_2_R", "SK_R_Ring03", "RightHandRing3"],
    "右中指１": ["CC_Base_R_Mid1", "cf_J_Hand_Middle01_R", "mixamorig:RightHandMiddle1", "ValveBiped.Bip01_R_Finger2", "bip_middle_0_R", "SK_R_Middle01", "RightHandMiddle1"],
    "右中指２": ["CC_Base_R_Mid2", "cf_J_Hand_Middle02_R", "mixamorig:RightHandMiddle2", "ValveBiped.Bip01_R_Finger21", "bip_middle_1_R", "SK_R_Middle02", "RightHandMiddle2"],
    "右中指３": ["CC_Base_R_Mid3", "cf_J_Hand_Middle03_R", "mixamorig:RightHandMiddle3", "ValveBiped.Bip01_R_Finger22", "bip_middle_2_R", "SK_R_Middle03", "RightHandMiddle3"],
    "右人指１": ["CC_Base_R_Index1", "cf_J_Hand_Index01_R", "mixamorig:RightHandIndex1", "ValveBiped.Bip01_R_Finger1", "bip_index_0_R", "SK_R_Index01", "RightHandIndex1"],
    "右人指２": ["CC_Base_R_Index2", "cf_J_Hand_Index02_R", "mixamorig:RightHandIndex2", "ValveBiped.Bip01_R_Finger11", "bip_index_1_R", "SK_R_Index02", "RightHandIndex2"],
    "右人指３": ["CC_Base_R_Index3", "cf_J_Hand_Index03_R", "mixamorig:RightHandIndex3", "ValveBiped.Bip01_R_Finger12", "bip_index_2_R", "SK_R_Index03", "RightHandIndex3"],
    "右親指０": ["CC_Base_R_Thumb1", "cf_J_Hand_Thumb01_R", "mixamorig:RightHandThumb1", "ValveBiped.Bip01_R_Finger0", "bip_thumb_0_R", "SK_R_Thumb01", "RightHandThumb1"],
    "右親指１": ["CC_Base_R_Thumb2", "cf_J_Hand_Thumb02_R", "mixamorig:RightHandThumb2", "ValveBiped.Bip01_R_Finger01", "bip_thumb_1_R", "SK_R_Thumb02", "RightHandThumb2"],
    "右親指２": ["CC_Base_R_Thumb3", "cf_J_Hand_Thumb03_R", "mixamorig:RightHandThumb3", "ValveBiped.Bip01_R_Finger02", "bip_thumb_2_R", "SK_R_Thumb03", "RightHandThumb3"],
    # Left hand fingers
    "左小指１": ["CC_Base_L_Pinky1", "cf_J_Hand_Little01_L", "mixamorig:LeftHandPinky1", "ValveBiped.Bip01_L_Finger4", "bip_pinky_0_L", "SK_L_Pinky01", "LeftHandPinky1"],
    "左小指２": ["CC_Base_L_Pinky2", "cf_J_Hand_Little02_L", "mixamorig:LeftHandPinky2", "ValveBiped.Bip01_L_Finger41", "bip_pinky_1_L", "SK_L_Pinky02", "LeftHandPinky2"],
    "左小指３": ["CC_Base_L_Pinky3", "cf_J_Hand_Little03_L", "mixamorig:LeftHandPinky3", "ValveBiped.Bip01_L_Finger42", "bip_pinky_2_L", "SK_L_Pinky03", "LeftHandPinky3"],
    "左薬指１": ["CC_Base_L_Ring1", "cf_J_Hand_Ring01_L", "mixamorig:LeftHandRing1", "ValveBiped.Bip01_L_Finger3", "bip_ring_0_L", "SK_L_Ring01", "LeftHandRing1"],
    "左薬指２": ["CC_Base_L_Ring2", "cf_J_Hand_Ring02_L", "mixamorig:LeftHandRing2", "ValveBiped.Bip01_L_Finger31", "bip_ring_1_L", "SK_L_Ring02", "LeftHandRing2"],
    "左薬指３": ["CC_Base_L_Ring3", "cf_J_Hand_Ring03_L", "mixamorig:LeftHandRing3", "ValveBiped.Bip01_L_Finger32", "bip_ring_2_L", "SK_L_Ring03", "LeftHandRing3"],
    "左中指１": ["CC_Base_L_Mid1", "cf_J_Hand_Middle01_L", "mixamorig:LeftHandMiddle1", "ValveBiped.Bip01_L_Finger2", "bip_middle_0_L", "SK_L_Middle01", "LeftHandMiddle1"],
    "左中指２": ["CC_Base_L_Mid2", "cf_J_Hand_Middle02_L", "mixamorig:LeftHandMiddle2", "ValveBiped.Bip01_L_Finger21", "bip_middle_1_L", "SK_L_Middle02", "LeftHandMiddle2"],
    "左中指３": ["CC_Base_L_Mid3", "cf_J_Hand_Middle03_L", "mixamorig:LeftHandMiddle3", "ValveBiped.Bip01_L_Finger22", "bip_middle_2_L", "SK_L_Middle03", "LeftHandMiddle3"],
    "左人指１": ["CC_Base_L_Index1", "cf_J_Hand_Index01_L", "mixamorig:LeftHandIndex1", "ValveBiped.Bip01_L_Finger1", "bip_index_0_L", "SK_L_Index01", "LeftHandIndex1"],
    "左人指２": ["CC_Base_L_Index2", "cf_J_Hand_Index02_L", "mixamorig:LeftHandIndex2", "ValveBiped.Bip01_L_Finger11", "bip_index_1_L", "SK_L_Index02", "LeftHandIndex2"],
    "左人指３": ["CC_Base_L_Index3", "cf_J_Hand_Index03_L", "mixamorig:LeftHandIndex3", "ValveBiped.Bip01_L_Finger12", "bip_index_2_L", "SK_L_Index03", "LeftHandIndex3"],
    "左親指０": ["CC_Base_L_Thumb1", "cf_J_Hand_Thumb01_L", "mixamorig:LeftHandThumb1", "ValveBiped.Bip01_L_Finger0", "bip_thumb_0_L", "SK_L_Thumb01", "LeftHandThumb1"],
    "左親指１": ["CC_Base_L_Thumb2", "cf_J_Hand_Thumb02_L", "mixamorig:LeftHandThumb2", "ValveBiped.Bip01_L_Finger01", "bip_thumb_1_L", "SK_L_Thumb02", "LeftHandThumb2"],
    "左親指２": ["CC_Base_L_Thumb3", "cf_J_Hand_Thumb03_L", "mixamorig:LeftHandThumb3", "ValveBiped.Bip01_L_Finger02", "bip_thumb_2_L", "SK_L_Thumb03", "LeftHandThumb3"],
}

arm_dict = {
    "右肩": ["CC_Base_R_Clavicle", "cf_s_shoulder02_R", "cf_J_Shoulder02_s_R", "mixamorig:RightShoulder", "ValveBiped.Bip01_R_Clavicle", "bip_collar_R", "SK_R_Shoulder", "cf_d_shoulder_R", "cf_j_shoulder_R", "RightShoulder","shoulder_ref.r","R_Clavicle"],
    "右腕": ["CC_Base_R_Upperarm", "CC_Base_R_UpperarmTwist01", "CC_Base_R_UpperarmTwist02", "cf_s_arm01_R", "cf_s_arm02_R", "cf_s_arm03_R", "cf_J_ArmUp01_s_R", "mixamorig:RightArm", "ValveBiped.Bip01_R_UpperArm", "bip_upperArm_R", "SK_R_Arm", "RightArm","arm_ref.r","R_Upperarm"],
    "右ひじ": ["CC_Base_R_Forearm", "CC_Base_R_ForearmTwist01", "CC_Base_R_ElbowShareBone", "cf_s_forearm01_R", "cf_s_wrist_R", "cf_s_forearm02_R", "cf_J_ArmLow01_s_R", "mixamorig:RightForeArm", "ValveBiped.Bip01_R_Forearm", "bip_lowerArm_R", "SK_R_ForeArm", "RightForeArm","forearm_ref.r","R_Forearm"],
    "右手首": ["CC_Base_R_Hand", "cf_s_hand_R", "cf_d_hand_R", "cf_J_Hand_s_R", "mixamorig:RightHand", "ValveBiped.Bip01_R_Hand", "bip_hand_R", "SK_R_Hand", "RightHand","hand_ref.r","R_Hand"],
    "左肩": ["CC_Base_L_Clavicle", "cf_s_shoulder02_L", "cf_J_Shoulder02_s_L", "mixamorig:LeftShoulder", "ValveBiped.Bip01_L_Clavicle", "bip_collar_L", "SK_L_Shoulder", "cf_d_shoulder_L", "cf_j_shoulder_L", "LeftShoulder","shoulder_ref.l","L_Clavicle"],
    "左腕": ["CC_Base_L_Upperarm", "CC_Base_L_UpperarmTwist01", "CC_Base_L_UpperarmTwist02", "cf_s_arm01_L", "cf_s_arm02_L", "cf_s_arm03_L", "cf_J_ArmUp01_s_L", "mixamorig:LeftArm", "ValveBiped.Bip01_L_UpperArm", "bip_upperArm_L", "SK_L_Arm", "LeftArm","arm_ref.l","L_Upperarm"],
    "左ひじ": ["CC_Base_L_Forearm", "CC_Base_L_ForearmTwist01", "CC_Base_L_ElbowShareBone", "cf_s_forearm01_L", "cf_s_wrist_L", "cf_s_forearm02_L", "cf_J_ArmLow01_s_L", "mixamorig:LeftForeArm", "ValveBiped.Bip01_L_Forearm", "bip_lowerArm_L", "SK_L_ForeArm", "LeftForeArm","forearm_ref.l","L_Forearm"],
    "左手首": ["CC_Base_L_Hand", "cf_s_hand_L", "cf_d_hand_L", "cf_J_Hand_s_L", "mixamorig:LeftHand", "ValveBiped.Bip01_L_Hand", "bip_hand_L", "SK_L_Hand", "LeftHand","hand_ref.l","L_Hand"],
}

leg_dict = {
    "右足": ["CC_Base_R_Thigh", "cf_s_thigh01_R", "cf_s_thigh02_R", "cf_s_thigh03_R", "cf_J_LegUp01_s_R", "mixamorig:RightUpLeg", "ValveBiped.Bip01_R_Thigh", "bip_hip_R", "SK_R_UpLeg", "RightUpLeg","thigh_ref.r","R_Thigh"],
    "右ひざ": ["CC_Base_R_Calf", "CC_Base_R_CalfTwist01", "CC_Base_R_KneeShareBone", "cf_s_leg01_R", "cf_s_leg02_R", "cf_s_leg03_R", "cf_J_LegLow01_s_R", "mixamorig:RightLeg", "ValveBiped.Bip01_R_Calf", "bip_knee_R", "SK_R_Leg", "RightLeg","leg_ref.r","R_Calf"],
    "右足首": ["CC_Base_R_Foot", "cf_J_Foot02_R", "mixamorig:RightFoot", "ValveBiped.Bip01_R_Foot", "bip_foot_R", "SK_R_Foot", "RightFoot","foot_ref.r","R_Foot"],
    "右つま先": ["CC_Base_R_ToeBase", "cf_J_Toes01_R", "mixamorig:RightToeBase", "ValveBiped.Bip01_R_Toe0", "bip_toe_R", "SK_R_Toes", "RightToeBase","toes_ref.r","R_ToeBase"],
    "左足": ["CC_Base_L_Thigh", "cf_J_LegUp01_s_L", "mixamorig:LeftUpLeg", "ValveBiped.Bip01_L_Thigh", "bip_hip_L", "SK_L_UpLeg", "LeftUpLeg","thigh_ref.l","L_Thigh"],
    "左ひざ": ["CC_Base_L_Calf", "CC_Base_L_CalfTwist01", "CC_Base_L_KneeShareBone", "cf_J_LegLow01_s_L", "mixamorig:LeftLeg", "ValveBiped.Bip01_L_Calf", "bip_knee_L", "SK_L_Leg", "LeftLeg","leg_ref.l","L_Calf"],
    "左足首": ["CC_Base_L_Foot", "cf_J_Foot02_L", "mixamorig:LeftFoot", "ValveBiped.Bip01_L_Foot", "bip_foot_L", "SK_L_Foot", "LeftFoot","foot_ref.l","L_Foot"],
    "左つま先": ["CC_Base_L_ToeBase", "cf_J_Toes01_L", "mixamorig:LeftToeBase", "ValveBiped.Bip01_L_Toe0", "bip_toe_L", "SK_L_Toes", "LeftToeBase","toes_ref.l","L_ToeBase"],
}

body_dict = {
    "腰": ["CC_Base_Hip", "CC_Base_Pelvis", "cf_s_waist02", "cf_J_Kosi01_s", "mixamorig:Hips", "ValveBiped.Bip01_Pelvis", "bip_pelvis", "SK_Hips", "Spine","spine_01_ref.x","Hip"],
    "下半身": ["cf_s_waist02", "cf_J_Kosi01_s", "ValveBiped.Bip01_Spine", "bip_spine_0", "Hips","root_ref.x","Pelvis"],
    "上半身": ["CC_Base_Waist", "cf_s_waist01", "mixamorig:Spine", "ValveBiped.Bip01_Spine1", "bip_spine_1", "SK_Spine01", "cf_J_Spine01_s", "Spine1","spine_02_ref.x","Waist"],
    "上半身2": ["CC_Base_Spine02", "mixamorig:Spine2", "cf_s_spine03", "cf_J_Spine03_s", "Spine2","spine_03_ref.x","Spine02"],
    "上半身1": ["CC_Base_Spine01", "mixamorig:Spine1", "ValveBiped.Bip01_Spine2", "bip_spine_2", "SK_Spine02", "cf_s_spine02", "cf_J_Spine02_s","Spine01"],
    "首": ["CC_Base_NeckTwist01", "CC_Base_NeckTwist02", "mixamorig:Neck", "ValveBiped.Bip01_Spine4", "bip_spine_3", "ValveBiped.Bip01_Neck1", "bip_neck", "SK_Neck", "cf_s_neck", "cf_J_Neck_s", "Neck","neck_ref.x","NeckTwist01"],
    "頭": ["CC_Base_Head", "CC_Base_FacialBone", "mixamorig:Head", "ValveBiped.Bip01_Head1", "bip_head", "SK_Head", "cf_s_head", "cf_J_Head_s", "Head","head_ref.x",""],
}


def get_all_bone_mappings():
    """Combine all bone mapping dictionaries into one"""
    all_mappings = {}
    for d in [finger_dict, arm_dict, leg_dict, body_dict]:
        all_mappings.update(d)
    return all_mappings


class RenameBonesToMMD(bpy.types.Operator):
    """Rename bones from various formats (Mixamo, Valve, CC, etc.) to MMD Japanese bone names"""
    bl_idname = "mmd_tools.rename_bones_to_mmd"
    bl_label = "Rename Bones to MMD"
    bl_description = "Rename bones from various formats (Mixamo, Valve, CC, etc.) to MMD Japanese bone names. Also sets the MMD bone name_j property"
    bl_options = {"REGISTER", "UNDO"}

    update_blender_name: bpy.props.BoolProperty(
        name="Update Blender Bone Name",
        description="Rename the actual Blender bone name to MMD Japanese name",
        default=True,
    )

    update_mmd_name: bpy.props.BoolProperty(
        name="Update MMD Bone Name (name_j)",
        description="Set the MMD bone name_j property to the Japanese name",
        default=True,
    )

    @classmethod
    def poll(cls, context):
        obj = context.active_object
        if obj is None:
            return False
        # Allow if active object is an armature or if we can find an MMD model root
        if obj.type == "ARMATURE":
            return True
        root = FnModel.find_root_object(obj)
        if root is not None:
            armature = FnModel.find_armature_object(root)
            return armature is not None
        return False

    def execute(self, context):
        obj = context.active_object
        
        # Find the armature
        if obj.type == "ARMATURE":
            armature = obj
        else:
            root = FnModel.find_root_object(obj)
            armature = FnModel.find_armature_object(root)
        
        if armature is None:
            self.report({"ERROR"}, "No armature found")
            return {"CANCELLED"}

        all_mappings = get_all_bone_mappings()
        
        # Store the original mode
        original_mode = armature.mode if context.active_object == armature else "OBJECT"
        
        # We need to work in edit mode to rename bones
        if self.update_blender_name:
            # Make sure armature is active and switch to edit mode
            bpy.context.view_layer.objects.active = armature
            bpy.ops.object.mode_set(mode="EDIT")
        
        renamed_count = 0
        mmd_name_updated_count = 0
        
        if self.update_blender_name:
            # Get all edit bones
            edit_bones = list(armature.data.edit_bones)
            
            # Create a mapping of current bone names to new names
            rename_map = {}
            
            for bone in edit_bones:
                for japanese_name, possible_names in all_mappings.items():
                    if bone.name in possible_names:
                        rename_map[bone.name] = japanese_name
                        break
            
            # Apply renames
            for old_name, new_name in rename_map.items():
                bone = armature.data.edit_bones.get(old_name)
                if bone:
                    bone.name = new_name
                    renamed_count += 1
                    self.report({"INFO"}, f"Renamed: {old_name} -> {new_name}")
            
            # Switch back to object mode
            bpy.ops.object.mode_set(mode="OBJECT")
        
        # Update MMD bone name_j property
        if self.update_mmd_name:
            for pose_bone in armature.pose.bones:
                mmd_bone = pose_bone.mmd_bone
                bone_name = pose_bone.name
                
                # Check if the bone name is already a Japanese MMD name
                if bone_name in all_mappings:
                    # Set name_j to the Japanese name
                    if mmd_bone.name_j != bone_name:
                        mmd_bone.name_j = bone_name
                        mmd_name_updated_count += 1
                else:
                    # Check if the bone name matches any source format
                    for japanese_name, possible_names in all_mappings.items():
                        if bone_name in possible_names:
                            if mmd_bone.name_j != japanese_name:
                                mmd_bone.name_j = japanese_name
                                mmd_name_updated_count += 1
                            break
        
        # Report results
        if renamed_count > 0 or mmd_name_updated_count > 0:
            msg = f"Bone renaming complete. Blender names: {renamed_count}, MMD names (name_j): {mmd_name_updated_count}"
            self.report({"INFO"}, msg)
        else:
            self.report({"WARNING"}, "No bones were renamed. The bone names may not match any known format.")
        
        return {"FINISHED"}

    def invoke(self, context, event):
        return context.window_manager.invoke_props_dialog(self)

    def draw(self, context):
        layout = self.layout
        layout.prop(self, "update_blender_name")
        layout.prop(self, "update_mmd_name")
