# student: CB018092 
# date: 2025/11/27
# topic: Income Tax Calculator
import subprocess

while True:
    mon_salary = int(input("Enter Your Monthly Salary: "))
    subprocess.run("clear", shell=True)
    info_str = "Up to 150,000\t\t\t\t\tRelief\t\t\t-"

    calc_salary = mon_salary
    mon_tax = 0
    if(calc_salary > 150000):
        calc_salary -= 150000 
        if(calc_salary>83333):
            mon_tax += 5000
            calc_salary -= 83333
            info_str += f"\nFirst 83,333 LKR\t\t\t\t6%\t\t\tRs 5,000"
            if(calc_salary>41666):
                mon_tax += 7500
                calc_salary -= 41667 
                info_str += f"\nNext 41,666 LKR\t\t\t\t\t18%\t\t\tRs 7,500"
                if(calc_salary>41666):
                    mon_tax += 10000
                    calc_salary -= 41667 
                    info_str += f"\nNext 41,666 LKR\t\t\t\t\t24%\t\t\tRs 10,000"
                    if(calc_salary>41666):
                        mon_tax += 12500
                        calc_salary -= 41667 
                        info_str += f"\nNext 41,666 LKR\t\t\t\t\t30%\t\t\tRs 12,500"
                        if(calc_salary>0):
                            # mon_tax += calc_salary*(0.36)
                            price = round((calc_salary * 36) / 100,2)
                            mon_tax += price
                            if(calc_salary>=100000):
                                info_str += f"\nNext {"{:,}".format(calc_salary)} LKR\t\t\t\t36%\t\t\tRs {"{:,}".format(price)}"
                            else:
                                info_str += f"\nNext {"{:,}".format(calc_salary)} LKR\t\t\t\t\t36%\t\t\tRs {"{:,}".format(price)}"
                    else:
                        # mon_tax += calc_salary*(0.30)
                        price = round((calc_salary * 30) / 100,2)
                        mon_tax += price
                        if(calc_salary<10000):
                            info_str += f"\nNext {"{:,}".format(calc_salary)} LKR\t\t\t\t\t\t30%\t\t\tRs {"{:,}".format(price)}"
                        else:
                            info_str += f"\nNext {"{:,}".format(calc_salary)} LKR\t\t\t\t\t30%\t\t\tRs {"{:,}".format(price)}"
                else:
                    # mon_tax += calc_salary*(0.24)
                    price = round((calc_salary * 24) / 100,2)
                    mon_tax += price
                    info_str += f"\nNext {"{:,}".format(calc_salary)} LKR\t\t\t\t\t24%\t\t\tRs {"{:,}".format(price)}"
            else:
                # mon_tax += calc_salary*(0.18)
                price = round((calc_salary * 18) / 100,2)
                mon_tax += price
                info_str += f"\nNext {"{:,}".format(calc_salary)} LKR\t\t\t\t\t18%\t\t\tRs {"{:,}".format(price)}"
        else:
            # mon_tax += calc_salary*(0.06)ss
            price = round((calc_salary * 6) / 100,2)
            mon_tax += price
            if(calc_salary<10000):
                info_str += f"\nFirst {"{:,}".format(calc_salary)} LKR\t\t\t\t\t6%\t\t\tRs {"{:,}".format(price)}"
            else:
                info_str += f"\nFirst {"{:,}".format(calc_salary)} LKR\t\t\t\t6%\t\t\tRs {"{:,}".format(price)}"
    else:
        mon_tax += 0

    print("Income Tax Calculator\n")
    print("+---------------------------------------------------------+")
    print(f"> Monthly Income (LKR)\t\t\t> Annual Income (LKR)")
    print(f"Rs {"{:,}".format(round(mon_salary,2))}\t\t\t\tRs {"{:,}".format(round(mon_salary*12,2))}")
    print(f"> Monthly Tax (LKR) \t\t\t> Annual Tax (LKR)")
    print(f"Rs {"{:,}".format(round(mon_tax,2))}\t\t\t\tRs {"{:,}".format(round(mon_tax*12,2))}")
    print("+---------------------------------------------------------+")
    # if(mon_tax>0):
    #     print(f"> Your monthly tax is {"{:,}".format(mon_tax)}\t\t|\tYour yearly tax is {"{:,}".format(mon_tax*12)}")
    # else:
    #     print(f"> Your monthly tax is 0\t\t\t|\tYour yearly tax is 0")
    
    print()
    print()
    print("+--------------------------------------------------------------------------------------+") 
    print(f"Monthly Salary (Annual Salary/12)\t|\tRate (%)\t|\tTax")
    print("+--------------------------------------------------------------------------------------+") 
    print(info_str)
    print("+--------------------------------------------------------------------------------------+") 
    print(f"Monthly Total\t\t\t\t\t\t\t\tRs {"{:,}".format(round(mon_tax,2))}")
    print("+--------------------------------------------------------------------------------------+") 
    print()
    if(input("Rerun ?(no - n, yes - any key): ")=="n"):
        break
        
