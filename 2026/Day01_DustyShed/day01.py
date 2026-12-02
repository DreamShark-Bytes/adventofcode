import os
import logging
import time
import datetime
# Libraries for this problem
import math

# Configurations --------------------------------
day = 1
sample_input = False
# logging.getLogger().setLevel(logging.DEBUG)
logging.basicConfig(level=logging.INFO)

# Global Variables ------------------------------
file_path = os.path.dirname(os.path.abspath(__file__)) + os.sep
input_file = 'sample_input.txt' if sample_input else 'input.txt'  # f'day{day:02d}_input.txt'
input_file = file_path + input_file

padding_size_large = 100
padding_size_medium = 45
padding_char = '-'

# Functions -------------------------------------
def get_input(problem_num):
    with open(input_file,'r') as f:
        ids = [x for x in f.read().split('\n')]
    return ids

def prob_1(input):
    data = get_counts(input)
    s = sorted(data, key=lambda x: x[1])
    top_3 = s[-3:]
    logging.debug(f"{top_3=}")
    top_3_ids = [int(x[0]) for x in top_3]
    logging.debug(f"{top_3_ids=}")
    solution = math.prod(top_3_ids)
    logging.info(f"{solution=}")


def prob_2(input):
    data = get_counts(input)
    s = sorted(data, key=lambda x: x[1])
    bottom_3 = s[:3]
    logging.debug(f"{bottom_3=}")
    bottom_3_ids = [int(x[0]) for x in bottom_3]
    logging.debug(f"{bottom_3_ids=}")
    solution = math.prod(bottom_3_ids)
    logging.info(f"{solution=}")


def get_counts(input):
    d = {}
    for i in input: 
        if i in d.keys():
            d[i] += 1
        else: 
            d[i] = 0
    
    data = d.items()
    logging.debug(f"{data=}")
    return data

def dusty_shed(problem_num):
    ids = get_input(input_file)
    logging.debug(f"{ids=}")
    if problem_num==1:
        prob_1(ids)
    if problem_num==2:
        prob_2(ids)

# Main ------------------------------------------
def handler():
	problems = {
		'1' : lambda: dusty_shed(problem_num=1), # Answer: 147517440
		'2' : lambda: dusty_shed(problem_num=2) # Answer is: 333520242
	}
	for prb_num, prb in problems.items():
		start_time = time.time()
		logging.info(f' day {day}, problem {prb_num} '.center(padding_size_large,padding_char))
		prb()
		logging.debug(f' --runtime= {datetime.timedelta(seconds=time.time() - start_time)}')

handler()