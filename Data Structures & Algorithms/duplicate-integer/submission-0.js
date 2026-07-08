class Solution {
    /**
     * @param {number[]} nums
     * @return {boolean}
     */
    hasDuplicate(nums) {
        const m = new Map();
        for (const i of nums) {
            if (m.has(i)){
                return true;
            } else {
                m.set(i, i);
            }
        }
        return false;
    }
}
