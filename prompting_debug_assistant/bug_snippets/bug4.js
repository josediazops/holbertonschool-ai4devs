function findMax(numbers) {
  let max = 0;
  for (let i = 0; i < numbers.length; i++) {
    if (numbers[i] > max) {
      max = numbers[i];
    }
  }
  return max;
}

function applyDiscount(price, percent) {
  // Intended: reduce the price by `percent` percent
  return price - price * percent;
}

console.log(findMax([3, 9, 2]));     // expected 9  (works)
console.log(findMax([-5, -2, -9]));  // expected -2
console.log(applyDiscount(200, 20)); // expected 160
