#1.
"""
list1=list(map(int,input().split()))
set1=set(map(int,input().split()))
common=[num for num in list1 if num in set1]
print(common)
"""
"""
list1=list(map(int,input().split()))
set1=set(map(int,input().split()))
l=set(list1)
common=list(set1.intersection(l))
print(common)
"""


#2.
"""
answerkey=input()
n=int(input())
scores=[]
for i in range(0,n):
    studentanswer=input()
    score=0
    for i in range(len(answerkey)):
        if studentanswer[i]==answerkey[i]:
            score+=1
    scores.append([score])
print(scores)
"""
"""
#3
def avatar(speciesinfo):
    Flora=0
    Fauna=0
    speciescount={}
    speciesarea={}
    mostbiodiversearea=""
    maxspeciescount=0
    for species,type,area in speciesinfo:
        if type=="Flora":
            Flora+=1
            speciescount["Flora"]=Flora
        elif type=="Fauna":
            Fauna+=1
            speciescount["Fauna"]=Fauna
        for region in area:
            if region not in speciesarea:
                speciesarea[region]=list()
            speciesarea[region].append(species)
        valleyspecies=speciesarea.get("Valley of Mo'ara")
        for region,species in speciesarea.items():
            if len(species)>maxspeciescount:
                maxspeciescount=len(species)
                mostbiodiversearea=region
        print(speciescount)
        print(f'species in Valley of Moara:{valleyspecies}')
        print(f'Region with Greatest Biodiversity:{mostbiodiversearea}')
speciesinfo=[("Helicoradian", "Flora", ["Valley of Mo'ara", "Hallelujah Mountains"]),("Direhorse", "Fauna", ["valley of mo'ara"]),]
avatar(speciesinfo)

"""

            
#4

"""
def armydata(armyinfo):
    
    totalstrengths=[]
    largestcavalryarmy=""
    largestcavalrycount=0
    commanderwithmostinfantry=""
    maxinfantrycount=0
    for army_name,commander_name,soldiers in armyinfo:
        totalstrength=sum(soldiers.values())
        totalstrengths.append(f"{army_name}:{totalstrength}")
        cavalry_count=soldiers.get("Cavalry")
        if cavalry_count>largestcavalrycount:
            largestcavalrycount=cavalry_count
            largestcavalryarmy=army_name
        infantrycount=soldiers.get("Infantry")
        if infantrycount>maxinfantrycount:
            maxinfantrycount=infantrycount
            commanderwithmostinfantry=commander_name
        

    print(totalstrengths)   
    print(f'army with largest cavalry:{largestcavalryarmy}')
    print(f'commander with most infantry:{commanderwithmostinfantry}')
armyinfo = [
    ("Kuntala Army", "Kumar Varma", {"Infantry": 100000, "Cavalry": 2000, "Archers": 3000}),
    ("Mahishmati Army", "Bhallaladeva", {"Infantry": 8000, "Cavalry": 3000, "Archers": 4000})
]

armydata(armyinfo)

"""
#5



def iss(info):
    n=int(input())
    astronomy=0
    physics=0
    biology=0
    list1=[]
    list2=[]
    list3=[]
    list4=[]
    
    i=1
    while i<=n:
        for exp,sub,country,year in info:
            if sub=="Astronomy":
               astronomy+=1
               list1.append(exp)
            elif sub=="Physics":
               physics+=1
               list2.append(exp)
            elif sub=="Biology":
               biology+=1
               list3.append(exp)
            i+=1
    list1.insert(0,f"Astronomy:{astronomy}")
    list2.insert(0,f"Physics:{physics}")
    list3.insert(0,f"Biology:{biology}")
    print(list1)
    print(list2)
    print(list3)
    
info=[("Microgravity Impact on Cells", "Biology","USA:Russia",2018),
("Star Mapping","Astronomy","Canada:Japan:USA",2019),
("Fluid Behavior","Physics","Germany",2020),
("Galactic Composition","Astronomy","Italy:France:Germany",2021)]
iss(info)



  

        





     

    








    