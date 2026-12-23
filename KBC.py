#KBC game
import Ques as que, Options as Op, Answers as Ans, prize as pz
import random as rand

Ez_ques= que.Easy
Med_ques= que.Medium
Hard_ques= que.Hard
Uhard_ques= que.Ultra_Hard
Easy_opt= Op.Easy_Options
Med_opt= Op.Medium_Options
Hard_opt= Op.Hard_Options
Uhard_opt= Op.Ultra_Hard_Options
Ez_ans= [(ot,an) for row in Ans.Easy_Answers for ot,an in row.items() ]
Med_ans= [(ot,an) for row in Ans.Medium_Answers for ot,an in row.items() ]
Hard_ans= [(ot,an) for row in Ans.Hard_Answers for ot,an in row.items() ]
Uhard_ans= [(ot,an) for row in Ans.Ultra_Hard_Answers for ot,an in row.items() ]

def welcome():
    print("\n" + "="*40)
    print("             KBC")
    print("="*40)

    name=input("Enter Your name: ")
    name= name.strip().title()
    print("\n" + "="*40)
    print(f"          Welcome to KBC, {name}     ")
    print("="*40)

    return name

def prize_gen(count, ques_no, name):
    if count == ques_no:
        if count == 15:
            print("\n" + "="*40)
            print("       GRAND CONGRATULATIONS!")
            print("="*40)
            print("              YOU DID IT!")
            print(f"    {name} HAS ANSWERED ALL 15 QUESTIONS!")
            print(f"       {name} IS THE KBC CHAMPION!")
            print("\n       YOUR WINNINGS:")
            print(f"          ₹{pz.Prize[14]:,}")
            print(f"\n    WHAT AN EXTRAORDINARY PERFORMANCE BY {name}!!!!!")
            print(f"       HISTORY HAS BEEN MADE BY {name}!!!!!")
            print("="*40)
            return
        else:
            print(f'Congratulations, {name}!!!! You won ₹{pz.Prize[count-1]:,}!')
            return 

    elif count < 5 and ques_no == -1:
        print("\n" + "="*40)
        print("             GAME OVER!")
        print("="*40)
        print(f"Unfortunately, {name}, that's the wrong answer!")
        print(f"Your KBC journey comes to an end here, {name}.")
        print(f"{name}, you walk away with ₹0.")
        print("Don't lose heart! Every champion starts somewhere.")
        print(f"          BETTER LUCK NEXT TIME, {name}!")
        print("="*40)
        return

    elif count < 10 and ques_no == -1:
        print("\n" + "="*40)
        print("             GAME OVER!")
        print("="*40)
        print(f"That's not the correct answer, {name}!")
        print(f"Congratulations, {name}! You've secured your first milestone.")
        print(f"{name}, you are taking home ₹{pz.Prize[4]:,}!")
        print("A commendable effort. Well played!")
        print("="*40)
        return

    elif count < 15 and ques_no == -1:
        print("\n" + "="*40)
        print("             GAME OVER!")
        print("="*40)
        print(f"Unfortunately, {name}, your journey ends here.")
        print("But what an incredible performance!")
        print(f"{name}, you have secured ₹{pz.Prize[9]:,}!")
        print(f"You leave this hot seat with a remarkable achievement, {name}.")
        print(f"          WELL PLAYED, CHAMPION {name}!")
        print("="*40)
        return

def ques_generator(count,ques_no,name,ques,opt,answ,num):
    print(f'{ques_no}. {ques[num]}')
    print(opt[num])
    answer= input("Enter the Correct Option: ")

    while answer.strip().upper() not in ['A','B','C','D','']:
        print("Invalid Input","\nEnter The valid option-(a,b,c,d)\n")
        print(f'{ques_no}. {ques[num]}')
        print(opt[num])
        answer= input("Enter the Correct Option: ")
    else:
        if answer.strip().lower()== answ[num][0].lower():
            print("Correct Answer")
            count+=1
            prize_gen(count,ques_no,name)
            print()
            ques_no+=1
        else: 
            print("Wrong Answer...")
            return count,-1,name

    return count,ques_no,name

def start():
    count=0
    ques_no=1
    Name=welcome()
    ez_used=set()
    med_used=set()
    hard_used=set()
    Uhard_used=set()

    result=(count,ques_no,Name)    

    for i in range(0,15):
        
        if count<5:
            ez_num= rand.randrange(0,25)
            while ez_num in ez_used:
                ez_num= rand.randrange(0,25)
            ez_used.add(ez_num)

            result= ques_generator(*result,Ez_ques,Easy_opt,Ez_ans,ez_num)
            count,ques_no,Name= result
            if result[1]==-1:
                prize_gen(*result)
                break
            else:
                continue   

        elif count>=5 and count<10:
            med_num= rand.randrange(0,25)
            while med_num in med_used:
                med_num= rand.randrange(0,25)
            med_used.add(med_num)
            
            result= ques_generator(*result,Med_ques,Med_opt,Med_ans,med_num)
            count,ques_no,Name= result
            if result[1]==-1:
                    prize_gen(*result)
                    break
            else:
                continue   

        elif count>=10 and count<13:
            hard_num= rand.randrange(0,25)
            while hard_num in hard_used:
                hard_num= rand.randrange(0,25)
            hard_used.add(hard_num)
            
            result= ques_generator(*result,Hard_ques,Hard_opt,Hard_ans,hard_num)
            count,ques_no,Name= result
            if result[1]==-1:
                prize_gen(*result)
                break
            else:
                continue   

        elif count>=13 and count<15:
            Uhard_num= rand.randrange(0,25)
            while Uhard_num in Uhard_used:
                Uhard_num= rand.randrange(0,25)
            Uhard_used.add(Uhard_num)
            
            result= ques_generator(*result,Uhard_ques,Uhard_opt,Uhard_ans,Uhard_num)
            count,ques_no,Name= result
            if result[1]==-1:
                prize_gen(*result)
                break
            else:
                continue   

start()


    

    



