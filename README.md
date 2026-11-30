# Fascicule mini ARCO - Symétrie (version française)

Fascicule d'activités de symétrie pour boîtier Veritech, traduit et nettoyé à partir
du livret espagnol « mini ARCO - Simetría » (Groupe Alquerque, Séville).

## Contenu

- `miniarco-simetrie-FR.pdf` : le fascicule final (7 pages)
  - 5 fiches d'activités (symétries axiales sur quadrillage, motifs, lettres, figures)
  - 1 page Notice (grille vierge de 12 cases pour l'étui Veritech)
  - 1 page Corrigé (grilles de réponses des 5 fiches)
- `numbers.json` : numérotation des figures questions/réponses de chaque fiche
- `matching.json` : appariement question -> réponse par fiche (indice de similarité informatif)
- `corrige.json` : corrigés au format Veritech (numéro de question -> numéro de case)
- `build_pdf.py` : script de construction du PDF (nettoyage, traduction, notice, corrigé)
- `finalize.py` : validation des appariements (bijections, exemple officiel) et génération du corrigé

## Fonctionnement Veritech

Chaque figure de la fiche porte un numéro ; l'enfant place la pastille de ce numéro sur
la case de l'étui contenant l'image symétrique. Le corrigé donne, pour chaque numéro de
question, le numéro de la case réponse.

Exemple officiel (fiche 1) : la figure 2 correspond à la case 5.

## Reconstruction du PDF

```
python finalize.py
python build_pdf.py
```

Nécessite : Python 3, PyMuPDF, PIL, NumPy.
