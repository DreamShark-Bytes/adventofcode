import os
import logging
import sys
import time
import datetime
# Libraries for this problem
import math

# Configurations --------------------------------
day = 3
sample_input = False

# Global Variables ------------------------------
file_path = os.path.dirname(os.path.abspath(__file__)) + os.sep
input_file = 'sample_input.txt' if sample_input else 'input.txt'  # f'day{day:02d}_input.txt'
input_file = file_path + input_file

# Logging ---------------------------------------
class SelectiveInPlaceHandler(logging.StreamHandler):
    def emit(self, record):
        # Check if 'in_place=True' was passed via extra={...}
        if getattr(record, "in_place", False):
            self.terminator = "\r"
        else:
            self.terminator = "\n"
        super().emit(record)

logger = logging.getLogger("selective_progress")
logger.setLevel(logging.INFO)
# logger.propagate = False  # Prevents the root logger from printing a duplicate line with \n

handler = SelectiveInPlaceHandler(sys.stdout)
logger.addHandler(handler)

padding_size_large = 100
padding_size_medium = 45
padding_char = '-'

def indent_log(indent, log_msg):
	indent_char = '-'
	indent_size = 3
	return ("|" + (indent_char * indent_size)) * indent + log_msg

# Functions -------------------------------------
def get_input(input_file):
    with open(input_file,'r') as f:
        data = [x for x in f.read().split('\n')]
    return data


def prob_1(input_file):
	data = get_input(input_file)
	# --------------------------------
	logger.debug("\n" + "\n".join(data) + "\n")
	tree_map = data
	tree_char = "#"
	
	treesquare_count = 0

	"""
	Pseudo Code: 
	1. only look for squares "ahead" of the current tree (left and down)
	2. look right first 
		 check for out of bounds when looking down. 
	"""
	
	# loop through all trees first

	# for topleft_y, treeline in enumerate(tree_map):
	for y in range(len(tree_map)-1):
		topleft_y = y
		treeline = tree_map[y]
		# -----------------------
		topright_y = topleft_y
		tree_count = 0
		logger.debug(f"Checking line {topleft_y}, which is {treeline=}")
		topleft_x = -1
		topleft_x = treeline.find(tree_char, topleft_x+1)
		# if topleft_x == -1: continue
		while topleft_x != -1:
			tree_count += 1
			logger.debug(indent_log(1, f"{tree_count=} @ {topleft_y}:{topleft_x}"))

			# Now look right for the next tree
			topright_x = treeline.find(tree_char, topleft_x+1)
			
			while topright_x != -1:
				
				width = topright_x - topleft_x

				logger.debug(indent_log(2, f"Square Check for tree found at {topright_x}:{topright_y}, {width=}"))

				bottom_y = topleft_y + width

				#check if square goes out of bounds
				if bottom_y >= len(tree_map):
					logger.debug(indent_log(2, f"⚠️ BREAK: square goes out of bounds. {bottom_y=}, {len(tree_map)=}"))
					break

				bottomleft_x = topleft_x
				bottomright_x = topright_x

				# now check the other two trees
				tree_map[bottom_y][bottomleft_x] == tree_char 
				if (
					# Bottom Left
					tree_map[bottom_y][bottomleft_x] == tree_char 
					and 
					# Bottom Right
					tree_map[bottom_y][bottomright_x] == tree_char 
					):
					treesquare_count += 1
					logger.debug(indent_log(2, f"✅ Tree {treesquare_count} found at: {topleft_x}/{topleft_y} (X/Y), {width=}"))

				# find next tree for square to existing found tree
				topright_x = treeline.find(tree_char, topright_x+1)
			# find next tree in treeline
			topleft_x = treeline.find(tree_char, topleft_x+1)

	logger.info(f"Tree squares found: {treesquare_count}")

def prob_2(input_file):
	data = get_input(input_file)
	logger.debug("\n" + "\n".join(data) + "\n")

	treesquare_count = 0

	forest_width = len(data[0])
	forest_height = len(data)

	tree_char = "#"
	tree_locations = []
	for index_y, value_treeline in enumerate(data):
		for index_x, value_plot in enumerate(value_treeline):
			if value_plot == tree_char: 
				tup = (index_x, index_y)
				tree_locations.append(tup)

	logger.info(f"{forest_width=}, {forest_height=}, {len(tree_locations)=}")

	# Mmm fun, speed is On^2
	topleft_count = 0
	for topleft_x, topleft_y in tree_locations:
		topleft_count+=1
		logger.debug(f"Checking tree {topleft_x}:{topleft_y}  (x:y)")
		if (
			topleft_x >= forest_width-1
			or topleft_y >= forest_height-1
		): 
			logger.debug(indent_log(1, f"❌ Edge of forest, no square possible"))
			continue 
		topright_count = 0
		for topright_x, topright_y in tree_locations:
			topright_count += 1
			logger.info(f"Trees Found: {treesquare_count}: {topleft_count=}, {topright_count=}", extra={"in_place": True})
			square_x = topright_x - topleft_x
			square_y = topright_y - topleft_y

			logger.debug(indent_log(1, f"Checking {topright_x}:{topright_y}  (x:y), square offsets: {square_x}:{square_y}"))

			bottomleft_x = topleft_x - square_y
			bottomleft_y = topleft_y + square_x

			bottomright_x = bottomleft_x + square_x
			bottomright_y = bottomleft_y + square_y

			# Check that square is:
			# 	- not looking backwards (up or left) (or rotation is >=0° and < 90°)
			# 	- does not extend beyond the boundaries of the forest
			if (
				square_x <= 0 # this also happens to make sure we're not at the same point
				or square_y < 0 
			):
				logger.debug(indent_log(2, f"✖️ Square rotated incorrectly. square offset: {square_x}:{square_y}"))
				continue
			elif (
				# BOTTOM LEFT coordinate check
				# only check X since Y is max when rotated 0° (since we restrict square rotation between 0° and 90°)
				bottomleft_x < 0
				# BOTTOM RIGHT coordinate check
				# only check Y since X is max when rotated 0° (since we restrict square rotation between 0° and 90°)
				or bottomright_y >= forest_height
			): 
				logger.debug(indent_log(2, f"⚠️ Square is OUT OF BOUNDS square offset: {bottomleft_x=} and {bottomright_y=}"))
				continue
			# If it passed those checks, then we got ourselves a square
			bottomleft_plot = data[bottomleft_y][bottomleft_x]
			bottomright_plot = data[bottomright_y][bottomright_x]
			if (
				bottomleft_plot == tree_char
				and
				bottomright_plot == tree_char
			): 
				treesquare_count += 1
				logger.debug(indent_log(2, f"✅ Tree {treesquare_count} found!"))
			else: 
				logger.debug(indent_log(2, f"🪨 One of the bottom points is not a tree: {bottomleft_plot=}, {bottomright_plot=}"))

	logger.info(f"Tree squares found: {treesquare_count}")



# Main ------------------------------------------
def handler():
	problems = {
		# '1' : lambda: prob_1(input_file), # Answer: 336
		'2' : lambda: prob_2(input_file) # Answer is: 1548
	}
	for prb_num, prb in problems.items():
		start_time = time.time()
		logger.info(f' day {day}, problem {prb_num} '.center(padding_size_large,padding_char))
		prb()
		logger.debug(f' --runtime= {datetime.timedelta(seconds=time.time() - start_time)}')

handler()