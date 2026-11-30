import json, sys

matching = json.load(open('matching.json'))
numbers = json.load(open('numbers.json'))

corr = {}
problems = []
for page in ['p1','p2','p3','p4','p7']:
    Q = numbers[page]['Q']
    A = numbers[page]['A']
    if sorted(Q) != list(range(1,13)):
        problems.append(f'{page} Q pas une permutation de 1..12: {Q}')
    if sorted(A) != list(range(1,13)):
        problems.append(f'{page} A pas une permutation de 1..12: {A}')
    pairs = []
    for qi in range(12):
        aj, score = matching[page][str(qi)]
        pairs.append([Q[qi], A[aj]])
    pairs.sort()
    # doublons interdits côté question et côté réponse
    qs = [q for q,_ in pairs]; as_ = [a for _,a in pairs]
    if len(set(qs))<12: problems.append(f'{page} questions en doublon')
    if len(set(as_))<12: problems.append(f'{page} réponses en doublon')
    corr[page] = pairs

if problems:
    print('PROBLEMES:')
    for p in problems: print(' -', p)
    sys.exit(1)

# vérification exemple officiel : p1, question n°2 -> réponse n°5
ex = [p for p in corr['p1'] if p[0]==2]
print('Exemple officiel p1 : question 2 ->', ex[0][1] if ex else '??', '(attendu 5)')

json.dump(corr, open('corrige.json','w'), indent=1)
print('corrige.json écrit')
for page in ['p1','p2','p3','p4','p7']:
    print(page, ' '.join(f'{q}→{a}' for q,a in corr[page]))
