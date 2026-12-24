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
SIDE_OUTLET_FROM_BOTTOM = 15.19   # M  lowest side-outlet slot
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
GUSSET_DROP = 18.0  # plate and two ribs continue this far below the shelf to brace it
GUSSET_T  = 4.0
CUP_H     = 12.0    # cup side wall height (raised after fit check 1; 3.2 mm below the lowest side outlet)
RETURN_IN = 1.5     # how far the cup's front returns wrap over the front face
RETURN_T  = 1.6
LIP_H     = 2.0     # low front lip along the shelf, either side of the cord slot
EAR_T     = 4.0     # snap ear thickness (flexes sideways; stiffer after fit check 1)
EAR_Y0    = 126.0   # ears run from here (clears an adapter in the top side outlet) ...
EAR_Y1    = 144.0   # ... to here, above the side outlets
# Catches follow the bevel on the strip's front edges (fit check 1 showed flat
# hooks sit in front of the bevel and leave a gap).
BEVEL_DEPTH = 3.0   # D  bevel runs this far back from the front face ...
BEVEL_IN    = 5.0   # D  ... and this far in from the side face
CATCH_IN    = 4.0   # how far in along the bevel each catch reaches
EAR_PRELOAD = 0.3   # ears' catches sit this much 'into' the bevel, so they press the strip back
CUP_GAP     = 0.3   # the rigid cup catches keep this gap off the bevel
LEAD_IN     = 6.0   # ramp on the ear tips that spreads them as the strip is pushed in
SCREW_D   = 4.5     # optional backup screw holes (hidden behind the strip)
SCREW_Y   = (40.0, 100.0)

# ---- Apple 20W adapter in the lowest side outlets (rev 3) -------------------
# The cup's side walls are cut away to this outline plus ADAPTER_CLEAR all round.
ADAPTER_ALONG   = 42.5    # measured: face size along the strip's length (the prong-spacing direction)
ADAPTER_PRONGS  = 14.2    # measured: prongs, outside to outside
ADAPTER_CORNER_R = 7.0    # estimated from the owner's photo
ADAPTER_CLEAR   = 1.0
# PROVISIONAL -- not measured yet.  Do not print rev 3 until these are confirmed.
ADAPTER_ACROSS  = 42.5    # PROVISIONAL: face size across the strip's depth (assumed square)
SLOT_SPAN_ALONG = 14.8    # PROVISIONAL: low edge of lower slot to high edge of upper slot
SLOT_CENTRE_FROM_BACK = 24.75   # PROVISIONAL: slots' centre across the depth, from the strip's back face
BOTTOM_EDGE_BEVELLED = True     # PROVISIONAL: bottom front edge has the same bevel as the long edges
PROVISIONAL = ("ADAPTER_ACROSS", "SLOT_SPAN_ALONG", "SLOT_CENTRE_FROM_BACK", "BOTTOM_EDGE_BEVELLED")
