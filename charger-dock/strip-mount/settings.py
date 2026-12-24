"""
POWER STRIP MOUNT -- every dimension, in mm.
Strip: Utilitech UTPBUC032 (6 outlets, 3 USB).  Measured by owner 2026-12-24.
Axes: X = across the strip's width, Y = up along its length (0 = cord end),
      Z = out from the nightstand's back panel.
"""
# ---- Measured strip (owner's letters from the measuring list) -------------
STRIP_LEN      = 148.0    # A
STRIP_W        = 50.0     # B
STRIP_D        = 49.5     # C
FOOT_H         = 0.85     # E  rubber feet; the strip stands off the plate on these
COLLAR_DIA     = 12.35    # J  cord collar diameter
COLLAR_FROM_BACK = 14.0   # K  collar centre to the strip's back face (centred in width)
SWITCH_FROM_BOTTOM      = 6.26    # L  keep clear above this on the front face
# M (15.19) turned out to be the slot's distance from the back face, not from the bottom end; see SLOT_NEAR_BACK.
USB_FROM_TOP            = 9.16    # N
SIDE_OUTLET_FROM_TOP    = 37.80   # P  highest side-outlet slot

# ---- Fit clearances (tune these after the fit-check print) -----------------
CLEAR_W   = 0.30    # gap each side of the strip's width
CLEAR_D   = 0.40    # extra depth in front of the strip
SLOT_CLEAR = 1.25   # cord slot is this much wider than the collar

# ---- Mount geometry ---------------------------------------------------------
PLATE_T   = 3.0     # back plate thickness (flat face takes the adhesive)
WALL_T    = 4.0     # cup side walls (same as the ears so the plate edge is flush)
FLOOR_T   = 4.0     # shelf under the strip's cord end
CUP_H     = 25.0    # cup side wall height (the lowest side outlet's adapter starts about 41 mm up)
CATCH_H   = 12.0    # height of the bevel-following catches inside the cup; sets the slide-in distance
RETURN_IN = 1.5     # how far the cup's front returns wrap over the front face
RETURN_T  = 1.6
LIP_H     = 4.0     # flat front lip along the shelf; it bears on the flat face above the rounded bottom edge
EAR_T     = 4.0     # snap ear thickness (flexes sideways; stiffer after fit check 1)
EAR_Y0    = 126.0   # ears run from here (clears an adapter in the top side outlet) ...
EAR_Y1    = 144.0   # ... to here, above the side outlets
# Catches follow the bevel on the strip's front edges (fit check 1 showed flat
# hooks sit in front of the bevel and leave a gap).
BEVEL_DEPTH = 3.0   # D  bevel runs this far back from the front face ... (confirmed by fit check, rev 3)
BEVEL_IN    = 5.0   # D  ... and this far in from the side face
CATCH_IN    = 4.0   # how far in along the bevel each catch reaches
EAR_PRELOAD = 0.3   # ears' catches sit this much 'into' the bevel, so they press the strip back
CUP_GAP     = 0.3   # the rigid cup catches keep this gap off the bevel
LEAD_IN     = 6.0   # ramp on the ear tips that spreads them as the strip is pushed in
SCREW_D   = 4.5     # optional backup screw holes (hidden behind the strip)
SCREW_Y   = (40.0, 100.0)

# ---- Apple 20W adapter in the side outlets (rev 3, measured 2026-12-24) -----
ADAPTER_ALONG   = 42.5    # measured: body size along the strip's length (the prong-spacing direction)
ADAPTER_ACROSS  = 27.8    # measured: body size across the strip's depth
ADAPTER_OUT     = 41.0    # estimated from photo: how far it sticks out sideways (drawings only)
ADAPTER_CORNER_R = 5.0    # estimated from photo
ADAPTER_CLEAR   = 1.0     # wanted gap between an adapter and any part of the mount
SIDE_SLOTS_OUTER = 55.0   # measured: lowest slot edge to highest slot edge, across both outlets on one side
SLOT_NEAR_BACK  = 15.0    # measured: strip's back face to the near end of a side slot
SLOT_FAR_BACK   = 23.2    # measured: strip's back face to the far end of a side slot
SLOT_PAIR_SPAN  = 15.0    # ESTIMATE: one outlet's two slots, outer edge to outer edge (standard 12.7 mm blade spacing + slot width)
BOTTOM_ROUND_R  = 2.825   # measured: bottom end's front and back edges are rounded; its side edges are square
