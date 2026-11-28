fin=open("d:\\Users\\lucas\\Downloads\\ch_06_files_and_exceptions\\ch_06_Files_and_Exceptions\\10co2008CO_err.txt")
next(fin)
a=[]
for i in fin:
    i=i.strip()
    i=i.split()
    try:    
            i[0]=int(i[0].replace("/",""))
            i[1]=int(i[1].replace(":",""))
            i=float(i[2])
            a.append(i)
    except ValueError:
          continue
    except IndexError:
          continue

fin.close()
print(max(a))
print(min(a))