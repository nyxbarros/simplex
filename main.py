import Simplex

F = [
'''
	Min F = 100x + 150y
	SA	500x + 800y >= 10000
		100x + 150y <= 300
		10x + 15y <= 200
	x, y >= 0
	
''',
'''
  	Min F = 5x + 7y + 4z
 	SA:	10x + 15y + 8z ≥ 500
    	x ≤ 40
    	y ≥ 30
    	x, y, z ≤ 60
  	x, y, z ≥ 0

''',
'''
  	Max F = 10x + 7y + 4z
  	SA: 	2x + 1.5y + 1z ≤ 100
    	x ≥ 20
    	y + z ≤ 50
   	x ≤ 2y
   x, y, z ≥ 0

''',
'''
  	Max F = 8x + 6y + 10z
  	SA:	5x + 3y + 6z ≤ 120
    	2x + 3y + 1z ≤ 60
    	x ≥ 5
    	y ≥ 3
    	z ≤ x + y
  	x, y, z ≥ 0

''',
'''
  	Min F = 200x + 300y
  	SA:	50x + 40y ≥ 200 
    	30x + 60y ≥ 180   
    	20x + 30y ≥ 150     	
    	200x + 300y ≤ 3000   	
    	x ≤ 2y         
   x, y ≥ 0

''',
'''
  	Min F = 0.05x + 0.10y
  	SA:	x + y = 500        
    	x ≥ 150           
    	x + y ≥ 250         
    	100x + 200y ≥ 80000     
   x, y ≥ 0

''',
'''
  	Max F = 10x + 15y
  	SA:	2x + 3y ≤ 30      		
    	4x + 2y ≤ 40      	
    	500x + 700y ≤ 5000  		
    	10x + 15y ≥ 100   	
   x, y ≥ 0

''',
'''
  	Max F = x + y + z
  	SA:	0.50x + 0.30y + 1.00z ≤ 1000  
    	0.1x + 0.05y + 0.2z ≥ 50   
    	x ≥ 2y          
    	z ≤ 500         
   x, y, z ≥ 0

''',
'''
  	Min F = 20x + 25y
  	SA:
    	10x + 8y ≥ 100       
    	32x + 16y ≥ 400      
    	4x + 8y ≥ 200       
   x, y ≥ 0

''',
'''
  	Min F = 0.01x + 0.05y
  	SA:	x ≥ 500          
    	x + y ≥ 800       
    	100x + 50y ≥ 1000   
    	0.01x + 0.05y ≤ 200  
   x, y ≥ 0
'''

]


resp = []
for ind, i in enumerate(F):
	print(f'Problema {ind + 1}')
	s = Simplex.Simplex(i)
	resp.append(s)
	s.tabela.mostrar()
	print()
