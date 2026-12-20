const assert = require("node:assert");

function findMax(numbers) {
  let max = numbers[0];
  for (let i = 1; i < numbers.length; i++) {
    if (numbers[i] > max) {
      max = numbers[i];
    }
  }
  return max;
}

function applyDiscount(price, percent) {
  return price - (price * percent) / 100;
}

console.log(findMax([3, 9, 2]));
console.log(findMax([-5, -2, -9]));
console.log(applyDiscount(200, 20));
assert.strictEqual(findMax([3, 9, 2]), 9);
assert.strictEqual(findMax([-5, -2, -9]), -2);
assert.strictEqual(applyDiscount(200, 20), 160);
console.log("All tests passed");