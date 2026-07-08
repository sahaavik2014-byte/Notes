Total = 560
amountleft1 = Total%100 #60 left
notes100 = 560//100     #5 100 notes
amountleft2 = amountleft1%50 #10 left
notes50 = amountleft1//50  #1 50 note
notes10 = amountleft2//10   #1 10 note
TotalNotes = notes100+notes50+notes10
print("The total number of notes is ",TotalNotes)
