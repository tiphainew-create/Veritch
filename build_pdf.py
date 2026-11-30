import pymupdf, json, os

SRC = '/mnt/vibefs/uploads/54a3c1ae-9406-471e-ba02-d2e0f80074e4/xBuA6ahP-289427835-miniarco-simetria_restore.pdf'
OUT = '/workspace/scan/miniarco-simetrie-FR.pdf'

ORANGE = (0.769, 0.380, 0.075)          # fond de page (196,97,19)
WHITE  = (1, 1, 1)
BLUE   = (0x36/255, 0x5f/255, 0x91/255)  # 365f91 titres
PINK2  = (0.851, 0.388, 0.431)          # consigne p2
PINK3  = (0.843, 0.337, 0.373)          # consigne p3
PINK4  = (0.827, 0.533, 0.616)          # consigne verticale p4
GRAY   = (0.25, 0.25, 0.28)

FR_TITLE = 'JEUX DE SYMÉTRIE'
FR_HEAD  = 'ACTIVITÉ DU JEU MINI ARCO'

FR_MODE1 = ("Voici comment on travaille et on joue avec mini ARCO. Ouvre l'étui et pose "
            "les jetons, numéros rouges vers le haut, sur le couvercle lisse, en laissant "
            "libre le fond qui porte les numéros imprimés en noir. Choisis un jeton, par "
            "exemple le n° 2, et cherche sur cette page, parmi les figures numérotées en "
            "rouge, celle qui porte le n° 2. Reconnais-tu une étoile à laquelle il manque "
            "une moitié en noir ? Place alors le jeton dans l'étui mini ARCO, sur la case "
            "n° 5 imprimée en noir. Continue de la même façon avec les autres jetons, "
            "jusqu'à les avoir tous placés dans l'étui.")

FR_MODE2 = ("As-tu trouvé les 12 figures de cette page ? Tous les jetons sont-ils dans "
            "le fond de l'étui ? Referme-le maintenant et retourne-le de façon que le "
            "couvercle se retrouve en bas. Ouvre-le par le côté qui est devenu couvercle. "
            "Si ta réponse est correcte, la figure suivante apparaîtra.")

FR_CONSIGNE = {
    'p2': "Paires d'images reflétées dans le miroir.\nTrouve la paire correspondante.",
    'p3': "Images reflétées dans le miroir.\nTrouve l'image correspondante.",
    'p4': "Images reflétées dans le miroir. Trouve l'image correspondante reflétée dans le miroir.",
    'p7': "Trouve l'image du miroir.",
}

IMGMAP = {5:'clean/img-p1-x5.png', 10:'clean/img-p1-x10.png', 11:'clean/img-p1-x11.png',
          21:'clean/img-p2-x21.png', 22:'clean/img-p2-x22.png', 23:'clean/img-p2-x23.png',
          24:'clean/img-p2-x24.png',
          31:'clean/img-p3-x31.png', 32:'clean/img-p3-x32.png', 33:'clean/img-p3-x33.png',
          39:'clean/img-p4-x39.png', 40:'clean/img-p4-x40.png', 41:'clean/img-p4-x41.png',
          42:'clean/img-p4-x42.png', 43:'clean/img-p4-x43.png', 44:'clean/img-p4-x44.png',
          45:'clean/img-p4-x45.png',
          81:'clean/img-p7-x81.png', 82:'clean/img-p7-x82.png', 83:'clean/img-p7-x83.png',
          84:'clean/img-p7-x84.png', 85:'clean/img-p7-x85.png', 86:'clean/img-p7-x86.png'}

doc = pymupdf.open(SRC)

# 1. remplacer les images par les versions nettoyées
for xref, path in IMGMAP.items():
    page = doc[0]
    page.replace_image(xref, filename=os.path.abspath(path))

# 2. zones bitmap espagnoles -> peindre + texte français
def paint(page, rect, color):
    page.draw_rect(pymupdf.Rect(rect), color=None, fill=color, overlay=True)

def put(page, rect, text, color, size, rotate=0, align=pymupdf.TEXT_ALIGN_CENTER, font='hebo'):
    rect = pymupdf.Rect(rect)
    rc = page.insert_textbox(rect, text, fontsize=size, fontname=font,
                             color=color, rotate=rotate, align=align)
    if rc < 0:
        print(f'  !! texte trop grand pour {rect} (rc={rc}) taille {size}')

def put_line(page, x, y, text, color, size, font='hebo', center_x=None):
    if center_x is not None:
        w = pymupdf.get_text_length(text, fontname=font, fontsize=size)
        x = center_x - w / 2
    page.insert_text((x, y), text, fontsize=size, fontname=font, color=color)

# fond x5 : 1819x2573 px -> bbox (-3.7,-2.3,597.1,846.8) ; sx=0.33029 sy=0.33001
FX, FY, OX, OY = 0.33029, 0.33001, -3.7, -2.3
def bg(x0, y0, x1, y1):
    return (OX + x0*FX, OY + y0*FY, OX + x1*FX, OY + y1*FY)

for pno in [0, 1, 2, 3, 6]:
    page = doc[pno]
    # titre blanc sur orange
    r = bg(540, 60, 1650, 180)
    paint(page, r, ORANGE)
    put_line(page, 0, (r[1]+r[3])/2 + 10, FR_TITLE, WHITE, 28, center_x=(r[0]+r[2])/2)
    # crédits verticaux blancs sur orange (lecture vers le haut -> rotate 90)
    r = bg(56, 366, 205, 1075)
    paint(page, r, ORANGE)
    put(page, (r[0], r[1], r[2], r[3]), 'XIII Foire des Sciences de Séville', WHITE, 9, rotate=90)
    r = bg(76, 1965, 185, 2485)
    paint(page, r, ORANGE)
    put(page, (r[0], r[1], r[2], r[3]), 'Groupe Alquerque Séville', WHITE, 9, rotate=90)
    # vrai texte : titre ACTIVIDAD + consigne p7
    for b in page.get_text('dict')['blocks']:
        if b['type'] != 0: continue
        for l in b['lines']:
            for s in l['spans']:
                t = s['text'].strip()
                if t.startswith('ACTIVIDAD'):
                    page.add_redact_annot(pymupdf.Rect(s['bbox']))
                elif 'Busca la imagen del espejo' in t:
                    page.add_redact_annot(pymupdf.Rect(s['bbox']))
    if page.get_text().strip():
        page.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE)

# re-titres français (real text) : position d'origine (baseline y = bbox.y1 - 5)
tit_pos = {0: (136.3, 184.6), 1: (187.4, 157.5), 2: (193.6, 162.5),
           3: (191.1, 158.7), 6: (135.1, 158.0)}
for pno, (x, y) in tit_pos.items():
    put_line(doc[pno], x, y, FR_HEAD, BLUE, 20)

# page 7 : consigne française
put_line(doc[6], 135.1, 202.5, FR_CONSIGNE['p7'], BLUE, 16)

# p1 : colonnes droites x10 / x11 (texte tourné, lecture vers le bas -> rotate 270)
p = doc[0]
paint(p, (511, 203, 589, 480), WHITE)
put(p, (512, 205, 588, 478), FR_MODE1, GRAY, 6.8, rotate=270, align=pymupdf.TEXT_ALIGN_LEFT)
paint(p, (514, 539, 589, 816), WHITE)
put(p, (515, 541, 588, 814), FR_MODE2, GRAY, 6.8, rotate=270, align=pymupdf.TEXT_ALIGN_LEFT)

# p2 : consigne rose (x21 y17-158 px -> pt) strips : 0.4807 pt/px, origine (145.3,173.9)
p = doc[1]
SX, SY, OX2, OY2 = 0.4807, 0.4807, 145.3, 173.9
r = (OX2+60*SX, OY2+12*SY, OX2+828*SX, OY2+162*SY)
paint(p, r, WHITE)
put(p, (r[0]+4, r[1]+4, r[2]-4, r[3]-4), FR_CONSIGNE['p2'], PINK2, 14)

# p3 : en-tête (x31 y19-116 px) origine (159.9,178.9) scale 0.48
p = doc[2]
SX, SY, OX3, OY3 = 0.48, 0.48, 159.9, 178.9
r = (OX3+50*SX, OY3+12*SY, OX3+790*SX, OY3+122*SY)
paint(p, r, WHITE)
put(p, (r[0]+4, r[1]+4, r[2]-4, r[3]-4), FR_CONSIGNE['p3'], PINK3, 14)

# p4 : texte vertical rose bord droit (x820-888, y54-379 en p4-full) origine (145.1,175.1) scale 0.48
p = doc[3]
SX, SY, OX4, OY4 = 0.48, 0.48, 145.1, 175.1
r = (OX4+815*SX, OY4+45*SY, OX4+892*SX, OY4+460*SY)
paint(p, r, WHITE)
put(p, (r[0], r[1], r[2], r[3]), FR_CONSIGNE['p4'], PINK4, 8.2, rotate=270, align=pymupdf.TEXT_ALIGN_LEFT)

# 3. supprimer pages 5-6 (vides)
doc.delete_pages([4, 5])

# 4. page notice + corrigés
corr = json.load(open('corrige.json')) if os.path.exists('corrige.json') else {}

W, H = 595.22, 842.0
page = doc.new_page(width=W, height=H)
page.insert_textbox((50, 60, 545, 100), 'Notice - Jeu mini ARCO / Veritech',
                    fontsize=20, fontname='hebo', color=BLUE)
NOTICE = ("Ce fascicule se joue avec l'étui Veritech (12 cases) et ses 12 jetons numérotés, "
          "ou avec l'étui mini ARCO d'origine.\n\n"
          "1. Ouvre l'étui et pose les 12 jetons, numéros rouges vers le haut, sur le couvercle lisse.\n"
          "2. Choisis une question de la fiche : cherche parmi les images la paire correspondante "
          "(l'image reflétée dans le miroir) et repère le numéro noir de sa case.\n"
          "3. Place le jeton portant le numéro rouge de la question sur cette case noire.\n"
          "4. Quand les 12 jetons sont placés, ferme l'étui, retourne-le, puis rouvre-le : "
          "les motifs au dos des jetons doivent reconstituer la figure modèle.\n\n"
          "Grille de réponses à compléter (activité n° ___ ) :\n")
page.insert_textbox((50, 110, 545, 300), NOTICE, fontsize=11, fontname='helv', color=(0,0,0))
# grille vierge 12 cases (4 x 3)
x0, y0, cw, ch = 180, 330, 60, 60
for i in range(12):
    r_, c_ = divmod(i, 4)
    rect = pymupdf.Rect(x0 + c_*cw, y0 + r_*ch, x0 + (c_+1)*cw, y0 + (r_+1)*ch)
    page.draw_rect(rect, color=(0.2,0.2,0.2), width=1)
    page.insert_textbox((rect.x0+3, rect.y1-14, rect.x1-3, rect.y1-2), str(i+1),
                        fontsize=8, fontname='helv', color=(0.4,0.4,0.4), align=2)

if corr:
    page2 = doc.new_page(width=W, height=H)
    page2.insert_textbox((50, 50, 545, 90), 'Corrigé', fontsize=20, fontname='hebo', color=BLUE)
    names = {'p1': 'Fiche 1 - Grille 4 × 3', 'p2': 'Fiche 2 - Bandes',
             'p3': 'Fiche 3 - Lignes et cercles', 'p4': 'Fiche 4 - Dessins',
             'p7': 'Fiche 5 - Miroir 2 × 2'}
    y = 100
    for k in ['p1','p2','p3','p4','p7']:
        if k not in corr: continue
        page2.insert_textbox((50, y, 545, y+24), names[k], fontsize=12, fontname='hebo', color=BLUE)
        y += 24
        pairs = corr[k]
        line = '   '.join(f'{q}->{a}' for q, a in pairs)
        for start in range(0, len(pairs), 6):
            seg = pairs[start:start+6]
            page2.insert_textbox((50, y, 545, y+22), '    '.join(f'{q} -> {a}' for q, a in seg),
                                 fontsize=11, fontname='helv', color=(0,0,0))
            y += 22
        y += 12

doc.set_metadata({'title': 'Jeux de symétrie - mini ARCO (FR)', 'author': 'Grupo Alquerque (trad. FR)'})
doc.save(OUT, garbage=3, deflate=True)
print('OK ->', OUT, os.path.getsize(OUT), 'bytes, pages:', doc.page_count)
