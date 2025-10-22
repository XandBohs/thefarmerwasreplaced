while True:
	for i in range(get_world_size() / 2):
		for i in range(get_world_size() / 2):
			if can_harvest():
				harvest()
				plant(Entities.Bush)
			move(North)
			
			if can_harvest():
				harvest()
				plant(Entities.Tree)
			move(North)
		move(East)
		
		for i in range(get_world_size() / 2):
			if can_harvest():
				harvest()
				plant(Entities.Tree)
			move(North)
			
			if can_harvest():
				harvest()
				plant(Entities.Bush)
			move(North)
		move(East)
