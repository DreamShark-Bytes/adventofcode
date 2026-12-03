import os
import logging
import time
import datetime
# Libraries for this problem
import math

# Configurations --------------------------------
day = 2
sample_input = False

# Global Variables ------------------------------
file_path = os.path.dirname(os.path.abspath(__file__)) + os.sep
input_file = 'sample_input.txt' if sample_input else 'input.txt'  # f'day{day:02d}_input.txt'
input_file = file_path + input_file

logging.basicConfig(level=logging.INFO)
padding_size_large = 100
padding_size_medium = 45
padding_char = '-'

# Functions -------------------------------------
def get_input(input_file):
    with open(input_file,'r') as f:
        data = f.read()
    return data


def prob_1(input_file):
	data = get_input(input_file)
	# --------------------------------
	program = data
	pattern = 'roygbv'

	current_dist = 0
	
	for step, next_waypoint in enumerate(program):
		# if step >= 50: break
		current_pos_in_pattern = current_dist % len(pattern)
		current_waypoint = pattern[current_pos_in_pattern]

		#lay the "tracks" as needed, using the pattern. Start where we currently are and put the rest of the pattern ahead. 
		ahead = pattern[current_pos_in_pattern + 1:] + pattern[:current_pos_in_pattern+1]

		dist_to_next_waypoint = ahead.find(next_waypoint) + 1

		logging.debug(f"{step=} / {current_dist=} ::  {current_waypoint=}, {next_waypoint=}, {ahead=}, {dist_to_next_waypoint=}")

		current_dist += dist_to_next_waypoint
	logging.info(f"Total distance covered: {current_dist}")
	

def prob_2(input_file):
	data = get_input(input_file)
	logging.debug(f"{data=}")
	instructions = {}
	for point in data:
		if point in instructions.keys():
			instructions[point] += 1
		else:
			instructions[point] = 1
	logging.debug(f"{instructions=}")

	current_dist = 0
	pattern = "roygbv"

	steps = 0
	while instructions:
		current_pos_in_pattern = current_dist % len(pattern)
		current_waypoint = pattern[current_pos_in_pattern]

		#lay the "tracks" as needed, using the pattern. Start where we currently are and put the rest of the pattern ahead. 
		ahead = pattern[current_pos_in_pattern + 1:] + pattern[:current_pos_in_pattern+1]
		logging.debug(f"{ahead=}")

		for index, waypoint in enumerate(reversed(ahead)):
			if waypoint in instructions.keys():
				#Handle FIRST distance, then aggregate the rest
				next_waypoint = waypoint

				count = instructions[next_waypoint]
				initial_distance = ahead.find(next_waypoint) + 1
				cummulative_dist = initial_distance 
				
				#The rest is max distance
				if count > 1:
					cummulative_dist += len(pattern) * (count-1)
				
				logging.debug(f"{current_waypoint=}, {next_waypoint=}, {initial_distance=}, {count=}, {cummulative_dist=}")

				current_dist += cummulative_dist
				del instructions[waypoint]
				logging.debug(f"{instructions=}")

				break # leave the for loop, but stay in the while loop

	logging.info(f"Total distance covered: {current_dist}")



# Main ------------------------------------------
def handler():
	problems = {
		'1' : lambda: prob_1(input_file), # Answer: 3969
		'2' : lambda: prob_2(input_file) # Answer is: 6463
	}
	for prb_num, prb in problems.items():
		start_time = time.time()
		logging.info(f' day {day}, problem {prb_num} '.center(padding_size_large,padding_char))
		prb()
		logging.debug(f' --runtime= {datetime.timedelta(seconds=time.time() - start_time)}')

handler()