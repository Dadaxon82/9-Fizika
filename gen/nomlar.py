"""Kattaliklar nomi uch tilda. Mavzu faylida boshqacha nom kerak bo‘lsa, nomlar={…} bilan beriladi."""
FOIZ = "%"
_ = """
v0|boshlang‘ich tezlik|начальная скорость|initial speed
v|tezlik|скорость|speed
v1|birinchi tezlik|первая скорость|first speed
v2|ikkinchi tezlik|вторая скорость|second speed
Δv|tezlik o‘zgarishi|изменение скорости|change in speed
a|tezlanish|ускорение|acceleration
a1|birinchi tezlanish|первое ускорение|first acceleration
a2|ikkinchi tezlanish|второе ускорение|second acceleration
t|vaqt|время|time
t1|birinchi vaqt|первое время|first time
t2|ikkinchi vaqt|второе время|second time
s|yo‘l|путь|distance
s1|birinchi yo‘l|первый путь|first distance
s2|ikkinchi yo‘l|второй путь|second distance
g|erkin tushish tezlanishi|ускорение свободного падения|free-fall acceleration
h|balandlik|высота|height
m|massa|масса|mass
m1|birinchi massa|первая масса|first mass
m2|ikkinchi massa|вторая масса|second mass
F|kuch|сила|force
x|koordinata|координата|coordinate
Fx|kuchning gorizontal tashkil etuvchisi|горизонтальная составляющая силы|horizontal component of the force
Fy|kuchning vertikal tashkil etuvchisi|вертикальная составляющая силы|vertical component of the force
α|burchak|угол|angle
p|impuls|импульс|momentum
p1|birinchi impuls|первый импульс|first momentum
p2|ikkinchi impuls|второй импульс|second momentum
Δp|impuls o‘zgarishi|изменение импульса|change in momentum
Δt|ta’sir vaqti|время действия|contact time
E|energiya|энергия|energy
E1|birinchi energiya|первая энергия|first energy
E2|ikkinchi energiya|вторая энергия|second energy
A|ish|работа|work
η|FIK|КПД|efficiency
v3|umumiy tezlik|общая скорость|common velocity
h1|birinchi balandlik|первая высота|first height
h2|ikkinchi balandlik|вторая высота|second height
F1|birinchi kuch|первая сила|first force
F2|ikkinchi kuch|вторая сила|second force
F3|uchinchi kuch|третья сила|third force
P|vazn|вес|weight
N|tayanch reaksiya kuchi|сила реакции опоры|normal force
μ|ishqalanish koeffitsiyenti|коэффициент трения|coefficient of friction
k|bikrlik|жёсткость|spring constant
R|radius|радиус|radius
M|massa|масса|mass
u|oqim tezligi|скорость течения|speed of the current
b|kenglik|ширина|width
V|natijaviy tezlik|результирующая скорость|resultant velocity
x0|boshlang‘ich koordinata|начальная координата|initial coordinate
d|masofa|расстояние|separation
L|uzunlik|длина|length
l|yo‘l|путь|distance travelled
t3|uchinchi vaqt|третье время|third time
h0|boshlang‘ich balandlik|начальная высота|initial height
T|davr|период|period
n|nisbat|отношение|ratio
"""
QN = {q.split("|")[0]: tuple(q.split("|")[1:]) for q in _.strip().split("\n")}
