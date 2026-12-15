import os

TEXT = """ONE FORMULA, SAME FACE
FACE(never edit) Mara Venn,34:long oval,high cheekbones,narrow chin;wide-set almond hazel eyes,1-eye gap;straight low dark brows;straight nose,round tip;thin upper/full lower lip,L corner up;olive porous skin;moles L-cheek/R-jaw/above L-brow;black centre-part waves,low hairline.
STYLE+LIGHT:photoreal,85mm,shallow DOF,fine grain,no smoothing;palette teal shadow/amber skin/cream highlight only;soft key left 45° 5200K,amber rim right,low contrast,lifted blacks.
TEMPLATE:[FACE]+[STYLE+LIGHT]+{scene=rainy café}+{pose=3/4 chin level}+{wardrobe=rust coat}+{camera=85mm eye-level MCU};edit {} only,same seed/face-ref;neg:different person,plastic skin,neon,flash.
SCENES same Mara,locks fixed:1 café rain,rust coat,cup.2 rooftop dawn,denim,wind,bokeh.3 bookshop,cream sweater,reading.
CHECK reject if:moles/brows/nose/lips drift;eyes reshape/respace;hairline/part moves;key≠left 5200K/rim gone;palette creeps past teal/amber/cream;pores/grain lost;hands≠5 fingers;text warped."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT))
