SD=0
FD=0
C1=0
C2=0
SL=[["Sri lanka-> UK",11.45,["Sri lanka-> UK-> USA",19.45]],[["Sri lanka-> Singapore",4],["Sri lanka-> Singapore-> Japan",8],
["Sri lanka-> Singapore-> Japan-> USA",24],["Sri lanka-> Singapore-> Australia",11.25],["Sri lanka-> Singapore-> Japan-> Australia",18]],
            ["Sri lanka-> Japan",8,["Sri lanka-> Japan-> USA",24],["Sri lanka-> Japan-> Australia",18]],["Sri lanka-> Australia",9.25],
["as a final destination is not currently available from"]]
UK=["UK-USA",8 ]
JP=["Japan-> USA",16,"Japan-> Australia",7.5]
SP=["Singapore-> Japan",4,["Singapore-> Japan-> USA",20],"Singapore-> Australia",7.5,["Singapore-> Japan-> Australia",14]]
AU=["This starting destitnation is not currently available"]
USA=["This starting destitnation is not currently available"]

print('FlightRoutes Company')
print('Main Menu')
print('\n')

C1=input("1. Display all possible routes betwwen your desired countries with durations.(yes or no?)-")
C2=input("2. Display least time airline route between the two given countries.(yes or no?)-")
print('\n')
if(C1 == 'yes'):
  SD=input("Please enter your desired starting destination - ")
  FD=input("Please enter your desired final destination - ")
  print('\n')
  if(SD == 'srilanka' or SD == 'Srilanka' or SD == 'SRILANKA'):
    if(FD == 'usa' or FD == 'USA'):
       print('Route 1 : ',SL[0][2][0],'  Expected Duration :',SL[0][2][1],'Hours\n')
       print('Route 2 : ',SL[1][2][0],'  Expected Duration :',SL[1][2][1],'Hours\n')
       print('Route 3 : ',SL[2][2][0],'  Expected Duration :',SL[2][2][1],'Hours\n')
       if(C2 == 'yes'):
          print('Least timed route:')
          print('Route : ',SL[0][2][0],'  Expected Duration :',SL[0][2][1],'Hours\n')
       elif(C2 == 'no'):
          print('Thank you!')
       else:
          print('Please only choose between ( yes or no ), your input was not able to be read.')
    elif(FD == 'australia' or FD == 'Australia' or FD == 'AUSTRALIA'):
      print('Route 1 : ',SL[1][3][0],'  Expected Duration :',SL[1][3][1],'Hours\n')
      print('Route 2 : ',SL[1][4][0],'  Expected Duration :',SL[1][4][1],'Hours\n')
      print('Route 3 : ',SL[2][3][0],'  Expected Duration :',SL[2][3][1],'Hours\n')
      print('Route 4 : ',SL[3][0],'   Expected Duration :',SL[3][1],'Hours\n')
      if(C2 == 'yes'):
          print('Least timed route:')
          print('Route : ',SL[3][0],'   Expected Duration :',SL[3][1],'Hours\n')
      elif(C2 == 'no'):
          print('Thank you!')
      else:
          print('Please only choose between ( yes or no ), your input was not able to be read.')
    elif(FD == 'japan' or FD == 'Japan' or FD == 'JAPAN' ):
      print('Route 1 : ',SL[1][1][0],'  Expected Duration :',SL[1][1][1],'Hours\n')
      print('Route 2 : ',SL[2][0],' Expected Duration :',SL[2][1],'Hours\n')
      if(C2 == 'yes'):
          print('Least timed route:')
          print('Route : ',SL[2][0],'  Expected Duration :',SL[2][1],'Hours\n')
      elif(C2 == 'no'):
          print('Thank you!')
      else:
          print('Please only choose between ( yes or no ), your input was not able to be read.')
    elif(FD == 'singapore'or FD == 'Singapore' or FD == 'SINGAPORE' ):
      print('Route 1 : ',SL[1][0][0],' Expected Duration :',SL[1][0][1],'Hours\n')
      print('Route 2 : ',SL[1][1][0],' Expected Duration :',SL[1][1][1],'Hours\n')
      if(C2 == 'yes'):
          print('Least timed route:')
          print('Route : ',SL[1][0][0],' Expected Duration :',SL[1][0][1],'Hours\n')
      elif(C2 == 'no'):
          print('Thank you!')
      else:
          print('Please only choose between ( yes or no ), your input was not able to be read.') 
    elif(FD == 'uk' or FD == 'UK'):
      print('Route 1 : ',SL[0][0],' Expected Duration :',SL[0][1],'Hours\n')
      if(C2 == 'yes'):
          print('Least timed route:')
          print('Route : ',SL[0][0],' Expected Duration :',SL[0][1],'Hours\n')
      elif(C2 == 'no'):
          print('Thank you!')
      else:
          print('Please only choose between ( yes or no ), your input was not able to be read.')
    elif(FD == 'srilanka' or FD == 'Srilanka' or FD == 'SRILANKA'):
      print('You have chosen the same destination, please try a different final destination.')
    else:
      print(FD,SL[4][0],SD)

  elif(SD == 'singapore' or SD == 'Singapore' or SD == 'SINGAPORE'):
     if(FD == 'usa' or FD == 'USA'):
        print('Route 1 : ',SP[2][0],' Expected Duration :',SP[2][1],'Hours\n')
        if(C2 == 'yes'):
          print('Least timed route:')
          print('Route : ',SP[2][0],' Expected Duration :',SP[2][1],'Hours\n')
        elif(C2 == 'no'):
          print('Thank you!')
        else:
          print('Please only choose between ( yes or no ), your input was not able to be read.')
     elif(FD == 'australia' or FD == 'Australia' or FD == 'AUSTRALIA' ):
        print('Route 1 : ',SP[3],' Expected Duration :',SP[4],'Hours\n')
        print('Route 2 : ',SP[5][0],' Expected Duration :',SP[5][1],'Hours\n')
        if(C2 == 'yes'):
          print('Least timed route:')
          print('Route : ',SP[3],' Expected Duration :',SP[4],'Hours\n')
        elif(C2 == 'no'):
          print('Thank you!')
        else:
          print('Please only choose between ( yes or no ), your input was not able to be read.')
     elif(FD == 'japan' or FD == 'Japan' or FD == 'JAPAN'):
        print('Route 1 : ',SP[0],' Expected Duration :',SP[1],'Hours\n')
        if(C2 == 'yes'):
          print('Least timed route:')
          print('Route : ',SP[0],' Expected Duration :',SP[1],'Hours\n')
        elif(C2 =='no'):
          print('Thank you!')
        else:
          print('Please only choose between ( yes or no ), your input was not able to be read.')
     else:
         print(FD,SL[4][0],SD)

  elif(SD == 'uk' or SD == 'UK'):
     if(FD == 'usa' or FD == 'USA'):
       print('Route 1 : ',UK[0],' Expected Duration :',UK[1],'Hours\n')
       if(C2 == 'yes'):
          print('Least timed route:')
          print('Route : ',UK[0],' Expected Duration :',UK[1],'Hours\n')
       elif(C2 == 'no'):
          print('Thank you!')
       else:
          print('Please only choose between ( yes or no ), your input was not able to be read.')
     elif(FD == 'uk'):
       print('You have chosen the same destination, please try a different final destination.')
     else:
        print(FD,SL[4][0],SD)

  elif(SD == 'japan' or SD == 'Japan' or SD == 'JAPAN'):
    if(FD == 'usa' or FD == 'USA'):
       print('Route 1 : ',JP[0],' Expected Duration :',JP[1],'Hours\n')
       if(C2 == 'yes'):
          print('Least timed route:')
          print('Route : ',JP[0],' Expected Duration :',JP[1],'Hours\n')
       elif(C2 == 'no'):
          print('Thank you!')
       else:
          print('Please only choose between ( yes or no ), your input was not able to be read.')
    elif(FD == 'australia'):
       print('Route 1 : ',JP[2],' Expected Duration :',JP[3],'Hours\n')
       if(C2 == 'yes'):
          print('Least timed route:')
          print('Route : ',JP[2],' Expected Duration :',JP[3],'Hours\n')
       elif(C2 == 'no'):
          print('Thank you!')
       else:
          print('Please only choose between ( yes or no ), your input was not able to be read.')
    elif(FD == 'japan'):
       print('You have chosen the same destination, please try a different final destination.')
    else:
        print(FD,SL[4][0],SD)
  elif(SD == 'australia' or SD == 'Australia' or SD == 'AUSTRALIA'):
    print(AU[0])
  elif(SD == 'usa' or SD == 'USA'):
    print(USA[0])
  else:
    print('We currently dont operate with this country.')

elif(C1 == 'no'):
    SD=input("Please enter your desired starting destination - ")
    FD=input("Please enter your desired final destination - ")
    print('\n')
    if(SD == 'srilanka' or SD == 'Srilanka' or SD == 'SRILANKA'):
      if(FD == 'usa' or FD == 'USA'):
       if(C2 == 'yes'):
          print('Least timed route:')
          print('Route : ',SL[0][2][0],'  Expected Duration :',SL[0][2][1],'Hours\n')
       elif(C2 == 'no'):
          print('Thank you!')
       else:
          print('Please only choose between ( yes or no ), your input was not able to be read.')
      elif(FD == 'australia' or FD == 'Australia' or FD == 'AUSTRALIA'):
         if(C2 == 'yes'):
          print('Least timed route:')
          print('Route : ',SL[3][0],'   Expected Duration :',SL[3][1],'Hours\n')
         elif(C2 == 'no'):
          print('Thank you!')
         else:
          print('Please only choose between ( yes or no ), your input was not able to be read.')
      elif(FD == 'japan' or FD == 'Japan' or FD == 'JAPAN' ):
        if(C2 == 'yes'):
          print('Least timed route:')
          print('Route : ',SL[2][0],'  Expected Duration :',SL[2][1],'Hours\n')
        elif(C2 == 'no'):
          print('Thank you!')
        else:
          print('Please only choose between ( yes or no ), your input was not able to be read.')
      elif(FD == 'singapore'or FD == 'Singapore' or FD == 'SINGAPORE' ):
        if(C2 == 'yes'):
          print('Least timed route:')
          print('Route : ',SL[1][0][0],' Expected Duration :',SL[1][0][1],'Hours\n')
        elif(C2 == 'no'):
          print('Thank you!')
        else:
          print('Please only choose between ( yes or no ), your input was not able to be read.')
      elif(FD == 'uk' or FD == 'UK'):
        if(C2 == 'yes'):
          print('Least timed route:')
          print('Route : ',SL[0][0],' Expected Duration :',SL[0][1],'Hours\n')
        elif(C2 == 'no'):
          print('Thank you!')
        else:
          print('Please only choose between ( yes or no ), your input was not able to be read.')
      elif(FD == 'srilanka' or FD == 'Srilanka' or FD == 'SRILANKA'):
           print('You have chosen the same destination, please try a different final destination.')
      else:
           print(FD,SL[4][0],SD)

    elif(SD == 'singapore' or SD == 'Singapore' or SD == 'SINGAPORE'):
      if(FD == 'usa' or FD == 'USA'):
       if(C2 == 'yes'):
          print('Least timed route:')
          print('Route : ',SP[2][0],' Expected Duration :',SP[2][1],'Hours\n')
       elif(C2 == 'no'):
          print('Thank you!')
       else:
          print('Please only choose between ( yes or no ), your input was not able to be read.')
      elif(FD == 'australia' or FD == 'Australia' or FD == 'AUSTRALIA' ):
         if(C2 == 'yes'):
          print('Least timed route:')
          print('Route : ',SL[3],' Expected Duration :',SL[4],'Hours\n')
         elif(C2 == 'no'):
          print('Thank you!')
         else:
          print('Please only choose between ( yes or no ), your input was not able to be read.')
      elif(FD == 'japan' or FD == 'Japan' or FD == 'JAPAN'):
         if(C2 == 'yes'):
          print('Least timed route:')
          print('Route : ',SP[0],' Expected Duration :',SP[1],'Hours\n')
         elif(C2 == 'no'):
          print('Thank you!')
         else:
          print('Please only choose between ( yes or no ), your input was not able to be read.')
      elif('singapore'):
          print('You have chosen the same destination, please try a different final destination.')
      else:
         print(FD,SL[4][0],SD)
    elif(SD == 'uk' or SD == 'UK'):
     if(FD == 'usa' or FD == 'USA'):
       if(C2 == 'yes'):
          print('Least timed route:')
          print('Route : ',UK[0],' Expected Duration :',UK[1],'Hours\n')
       elif(C2 == 'no'):
          print('Thank you!')
       else:
          print('Please only choose between ( yes or no ), your input was not able to be read.')
     elif(FD == 'uk'):
       print('You have chosen the same destination, please try a different final destination.')
     else:
        print(FD,SL[4][0],SD)

    elif(SD == 'japan' or SD == 'Japan' or SD == 'JAPAN'):
     if(FD == 'usa' or FD == 'USA'):
       if(C2 == 'yes'):
          print('Least timed route:')
          print('Route : ',JP[0],' Expected Duration :',JP[1],'Hours\n')
       elif(C2 == 'no'):
          print('Thank you!')
       else:
          print('Please only choose between ( yes or no ), your input was not able to be read.')
     elif(FD == 'australia'):
        if(C2 == 'yes'):
          print('Least timed route:')
          print('Route : ',JP[2],' Expected Duration :',JP[3],'Hours\n')
        elif(C2 == 'no'):
          print('Thank you!')
        else:
          print('Please only choose between ( yes or no ), your input was not able to be read.')
     elif(FD == 'japan'):
       print('You have chosen the same destination, please try a different final destination.')
     else:
        print(FD,SL[4][0],SD)
    elif(SD == 'australia' or SD == 'Australia' or SD == 'AUSTRALIA'):
      print(AU[0])
    elif(SD == 'usa' or SD == 'USA'):
      print(USA[0])
    else:
      print('We currently dont operate with this country.')
else:
    print('Please only choose between ( yes or no ), your input was not able to be read.')






