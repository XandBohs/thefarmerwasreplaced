quantidade =  0

for i in range(get_world_size()):
	for i in range (get_world_size()):
		if get_ground_type() != Grounds.Soil:
			till()
		plant(Entities.Pumpkin)
		move(North)
	move(East)

while True:
	for i in range(get_world_size()):
		for i in range(get_world_size()):
			if get_entity_type() == Entities.Pumpkin:
				quantidade += 1				
			else:
				quantidade = 0
				plant(Entities.Pumpkin)
			if quantidade == get_world_size() * get_world_size():
				do_a_flip()
				harvest()
			move(North)
		move(East)
