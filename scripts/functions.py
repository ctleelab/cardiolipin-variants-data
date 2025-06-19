import numpy as np
import numpy.typing as npt
from typing import Tuple, Callable, List
from functools import partial
from scipy.stats import sem
import math

#statisitcal_inefficiency function 
def statistical_inefficiency(
    data,
    blocks : npt.NDArray[np.int32] = np.arange (1, 257, 1),
    discards: npt.NDArray[np.int32] = np.arange(0, 100, 10),
    ):

    #creates an empty array with the size based on the length of discards and block array (statistical inefficinecy array)
    SI = np.zeros((len(discards), len(blocks)))

    #we are looping over the discards array, i is the index in the the discard array
    #enumerate means indexing at 0,1,2,3 and pulling out that corresponding index value
    for i, discard in enumerate(discards):
        #Discard front bit of data
        #splits data based on the discard point
        #tells you which portion to discard based on what discard we are on
        #remainder is what is left after discard the specified chunk
        _, remainder = np.split(data, [int(discard / 100 * len(data))])
        #calculates the block average based on the remainder of data that now has the specified discarded data


        _, block_var, _ = _block_average(remainder, blocks)

        #index referes to the discards 
        #(block_var/block_var[0]) normalizes variance to the smallest block size
        #block size * block variance, want to see how much it varies within a block
        #high variation means those frames within the block are not correlated to one another?
        SI[i] = blocks * (block_var/block_var[0])

    return discards, blocks, SI



#_block_average function 
#inputs: data, specified block size
#tells you the type of data it takes in, in this case both are arrays 
#-> tells you what the output will be 
####in this case its a tuple (a list that cannot be changed), which in each index is an array 

def _block_average(
    data: npt.ArrayLike, blocks: npt.NDArray[np.int32] = np.arange(1, 100, 1)
) -> Tuple[npt.NDArray[np.double], npt.NDArray[np.double], npt.NDArray[np.double]]:
    #creating empty array for block_mean, block_var, block_sem
    block_mean = np.zeros((len(blocks)))
    block_var = np.zeros((len(blocks)))
    block_sem = np.zeros((len(blocks)))

    #for each block 
    for i, block in enumerate(blocks):
        # how the frames will be split depending on the block size 
        # block1 = [1,2,3]
        # block2 = [4,5,6]
        #(start, stop, step size, integers is the type of data)
        split_indices = np.arange(block, len(data), block, dtype=int)
        #error handeling when blocks are larger than the total number of frames 
        if block > len(data):
            block_mean[i] = np.nan
            block_var[i] = np.nan
            block_sem[i] = np.nan
            continue
        #np.fromiter(): creates a NumPy array from an interator
        #map function apply a mean function to each block
        blocked_data = np.fromiter(
            #map allows the mean to be applied to each split data 
            map(
                #calculate the mean, based on axis = 0 which is the frames 
                #partial is essential as it creates a new np.mean function that always used axis = 0 to calculate mean
                partial(np.mean, axis=0),
                #split data based on the indices created
                np.split(data, split_indices),
            ),
            dtype=np.double,
        )

        # Truncate number of blocks if not evenly divisible
        if len(data) % block:
            blocked_data = blocked_data[:-1]

        #storing of data for each block size as the index
        block_mean[i] = np.mean(blocked_data)
        block_var[i] = np.var(blocked_data, ddof=1)
        #standard error of mean 
        block_sem[i] = sem(blocked_data, ddof=1)

    return block_mean, block_var, block_sem


