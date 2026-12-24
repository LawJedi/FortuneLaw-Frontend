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
WALL_T    = 3.2     # cup side walls (same as the ears so the plate edge is flush)
FLOOR_T   = 3.0     # shelf under the strip's cord end
CUP_H     = 8.0     # cup side wall height (kept low so plugs clear it)
RETURN_IN = 1.5     # how far the cup's front returns wrap over the front face
RETURN_T  = 1.6
LIP_H     = 2.0     # low front lip along the shelf, either side of the cord slot
EAR_T     = 3.2     # snap ear thickness (flexes sideways)
EAR_Y0    = 126.0   # ears run from here ...
EAR_Y1    = 144.0   # ... to here, above the side outlets
BARB_IN   = 2.0     # how far each ear's barb catches the front face
BARB_LEN  = 3.0     # lead-in ramp length
SCREW_D   = 4.5     # optional backup screw holes (hidden behind the strip)
SCREW_Y   = (40.0, 100.0)
