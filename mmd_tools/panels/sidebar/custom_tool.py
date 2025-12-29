# -*- coding: utf-8 -*-
# Copyright 2024 MMD Tools authors
# This file is part of MMD Tools.

import bpy

from . import PT_PanelBase
from ...bpyutils import FnContext
from ...core.model import FnModel


class MMDToolsCustomToolPanel(PT_PanelBase, bpy.types.Panel):
    bl_idname = "OBJECT_PT_mmd_tools_custom_tool"
    bl_label = "Custom Tool"
    bl_order = 2  # This will position it after Scene Setup

    def draw(self, context: bpy.types.Context):
        layout = self.layout
        
        # --- Bone Renaming Tool (always show if armature is available) ---
        active_obj = context.active_object
        has_armature = False
        if active_obj is not None:
            if active_obj.type == "ARMATURE":
                has_armature = True
            else:
                root = FnModel.find_root_object(active_obj)
                if root is not None:
                    armature = FnModel.find_armature_object(root)
                    has_armature = armature is not None
        
        if has_armature:
            bone_box = layout.box()
            bone_box.label(text="Bone Renaming:", icon="BONE_DATA")
            bone_box.operator("mmd_tools.rename_bones_to_mmd", text="Rename Bones to MMD", icon="SORTALPHA")
            layout.separator()
        
        # Find the active MMD model's root object
        root = FnModel.find_root_object(active_obj)
        
        if root is None:
            if not has_armature:
                layout.label(text="No MMD model or armature selected", icon="INFO")
            return
            
        # Get the mmd_root property
        mmd_root = root.mmd_root
        
 
        # Add auto-export checkbox
        auto_export_box = layout.box()
        auto_export_box.label(text="Export Settings:", icon="EXPORT")
        auto_export_box.prop(mmd_root, "auto_export_enabled", text="Enable Auto-Export")

        # --- Custom: Add mesh for selected rigid body ---
        layout.separator()
        layout.operator("mmd_tools.add_mesh_for_rigidbody", text="Add Mesh for Selected Rigid Body", icon="MESH_CUBE")





