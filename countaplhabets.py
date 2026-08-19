str=input("Enter string:")
char_cnt={}
print(str)
for i in str:
    if i in char_cnt:
        char_cnt[i]+=1
    else:
        char_cnt[i]=1
print("\nCharacter count:")
for i,count in char_cnt.items():
    print(f"'{i}':{count}")