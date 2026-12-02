input = "vobbovyoybbvvryoyovbbrrbvvbbbyvyrboybyoovbybvbbborroovvvbvoyvovoybyybooybyyovvbbyoyroyobryryryyobovbbvyoyyyovorooyorbyobybrovbovoryrybbvvvbrbyoboyrroyybyrbvoorbovvbbryyoobovrobovrbyyyyvbrorryyorroryoyroobrvoyrbrybobbbbrvrrbbvrvvvorrvrovbrrbbrovvyrbovborbrrorybrvrvroyyboobroroorbovrvbrbvvbbooryoyryyvoobrboybvyyrbvyyyobvborvroovyyrybbrrbvobbbbrvrbroybbyyoybvboooobrovrorybovbbyybvvybrrbrbvyrrboboyroyoyybybrbyyrvroyrbrbovbbbbvoyoyrrrybbybbbbybbrrorbobooyoyryybbobobbbbrbbyyvbybrrovybvbrobybbyrvyobyyvrobybroboobrrbyobbvbvbrorvovyobvvovorvbovoroboboyyrobbrvvrbvbovyyoyvboobryyoorboyooybybyoroybobvyorybbrrboboobvobvrrybyvvobrybrrrbbybbyybbvborbbvbbbbvrybbvbrovyvyybroooyoyyrrvoybobybyyobbyvvobobbyyrbbrbvyrbyybboobvrbovyovvboyboyoybboyrvooorboobbboybvyrorryovrbyborrroorrvryyobyyoorvrbyvvyvbovvobvbrryyyybbrbrrybyvrbvrrrryoybrrrbyyvorybrryyobvbbvryryyroyrroooybrybbroovryovbyobybbbbboyrbovyrbrrbryrryrorbbrobbybyobvoybybvbrbyyyyryboobvyyvyy"

route = "roygbv"
optimal = "rvbgyo"

letter_count = {}

for letter in input:
    if letter in letter_count:
        letter_count[letter] += 1
    else:
        letter_count[letter] = 1
        
highest1 = 0
highest2 = 0
highest3 = 0
highest4 = 0
highest5 = 0
highest6 = 0
for number in letter_count.values():
    if number > highest1:
        highest6 = highest5
        highest5 = highest4
        highest4 = highest3
        highest3 = highest2
        highest2 = highest1
        highest1 = number
        continue  
    elif number > highest2:
        highest6 = highest5
        highest5 = highest4
        highest4 = highest3
        highest3 = highest2
        highest2 = number
        continue
    elif number >= highest3:
        highest6 = highest5
        highest5 = highest4
        highest4 = highest3
        highest3 = number
        continue
    elif number >= highest4:
        highest6 = highest5
        highest5 = highest4
        highest4 = number
        continue
    elif number >= highest5:
        highest6 = highest5
        highest5 = number
        continue
    elif number >= highest6:
        highest6 = number
        continue
    else:
        continue

for num, count in letter_count.items():
    if count in (highest1, highest2, highest3, highest4, highest5, highest6):
        print(f"{num}: {count} times")
        
        
distance = 0
pos = 0

# 6*r(177)
#5+6*v - 1(126)
#5+6*b - 1(249)
#4+6*y - 1(194)
#5+6*o -1(189)

# while sum(letter_count.values()) > 0:
#     best = None
#     highest = 0

#     for letter, count in letter_count.items():
#         if count > 0:
#             d = (route.index(letter) - pos) % 6

#             if d == 0:
#                 d = 6

#             if d > highest:
#                 highest = d
#                 best = letter

#     distance += highest
#     pos = route.index(best)
#     letter_count[best] -= 1

# print(distance)