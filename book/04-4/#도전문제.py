#1. 어떤 숫자가 사용됐는지 보여주는 프로그램. 나중에 다시 풀기
aa = [1,2,3,4,1,2,3,1,4,1,2,3]

counter_dict = {}

for i in aa :
    if i in counter_dict :
        counter_dict[i] += 1
    else:
        counter_dict[i] = 1
print(counter_dict)
print("사용된 숫자의 종류:", len(counter_dict))



#2 염기의 개수
dna='ctacaatgtcagtatacccattgcattagccgg'
print("염기 서열을 입력해주세요: ", dna)
set_dna= set(dna)
for i in set_dna :
    print('{}의 개수:'.format(i), dna.count(i))

# 3. 염기코돈 개수
print("염기 서열을 입력해주세요: ", dna)

# dna [0:3] # 012
# dna [3:6] # 345
# dna [6:9] # 678
# dna [9:12] # 345
# dna [12:15] # 678


counter = {}
for i in range(0,len(dna),3) :
    codon = dna[i:i+3]
    if len(codon) == 3 :
        if codon not in counter :
            counter[codon] = 0
        counter[codon] += 1
print(counter)
    
counter = {}
for i in range(0,len(dna),3) :
    codon = dna[i:i+3]
    if len(codon) == 3 :
        if codon not in counter :
            counter[codon] = 0
        counter[codon] += 1
print(counter)


#4. 2차원리스트 평탄화

list_a = [1,2,[3,4],5,[6,7],[8,9]]

new_list = []

for i in list_a :
    if type(i) == list :
        new_list.extend(i)
    else:
        new_list.append(i)
print(new_list)
    


