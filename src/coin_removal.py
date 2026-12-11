

def remove_coins(size:int,coins:list):
    order=[]
    head_counter=0
    for coin in coins:
        if coin=="H": head_counter+=1
    if head_counter%2==0:return False,order
    idx=0
    while idx<size:
        if coins[idx]=="H":
            order.append(idx)
            if (idx+1)<size:
                coins[idx+1]="T" if coins[idx+1]=="H" else "H"
            idx+=1
        else:
            i=idx+1
            while i<size:
                if coins[i]=="H":
                    order.append(i)
                    if (i+1)<size:
                        coins[i+1]="T" if coins[i+1]=="H" else "H"
                    m=i-1
                    while(m>=idx):
                        order.append(m)
                        m-=1
                    break
                i+=1
            idx=i+1
    return True,order




if __name__ == '__main__':
    Possible,order_of_removal=remove_coins(6,["H","T","H","T","T","H"])
    print(Possible)
    print(order_of_removal)


