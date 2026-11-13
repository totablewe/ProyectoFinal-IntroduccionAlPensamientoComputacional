class array () :

# valores  1) != 0 , 2) == 0 , 3) == Null or None , == undefined 	
	#constructor del arreglo
	def __init__ (self, capacidad, valores = None ) :
		#creando una lista vacia
		self.items = list ()
		for i in range (capacidad) :
			self.items.append (valores)
	
	def __len__ (self):
		return len(self.items)
	
	#conocer los elmentos dentro del arreglo	
	def __str__(self) :
		return str(self.items)
		
	# para poder recorer el arreglo con un ciclo for, while, ...
	def __iter__(self):
		return iter(self.items)

	# recuperar un elemento dado un índice		
	def __getitem__ (self, index) :
		return self.items[index]
	
	#asigar un elemento dado un índice	
	def __setitem__(self, index, new_item) :
		self.items[index] = new_item
