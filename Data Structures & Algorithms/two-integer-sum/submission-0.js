class Solution {
    /**
     * @param {number[]} nums
     * @param {number} target
     * @return {number[]}
     */
    twoSum(nums, target) {
        //target minus the first item in array, then store it in a value named value1
        // find value 1 in the array and grab the array index for value1 

        for (let i=0; i< nums.length; i++) {
            const value1= target- nums[i]
            const value1index = nums.indexOf(value1)
            const final = [nums.indexOf(nums[i]),value1index]
            return final;

            //past test but incorrect
        }
    }
}
