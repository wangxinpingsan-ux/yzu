population_dict = {'California': 38332521, 'Texas': 26448193,'New York':
19651127,'Florida': 19552860,'Illinois': 12882135}
area_dict = {'California': 423967, 'Texas': 695662, 'New York': 141297, 'Florida':
170312, 'Illinois': 149995}
density={}
for i in population_dict:
    density[i]=population_dict[i]/area_dict[i]
print("state               population           area   density")
for i in density:
    print(f"{i:<20s}{population_dict[i]:<20d}{area_dict[i]:<10d}{density[i]:.3f}")
