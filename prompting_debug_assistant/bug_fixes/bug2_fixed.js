const assert = require("node:assert");

function countVowels(text) {
  const vowels = ["a", "e", "i", "o", "u"];
  let count = 0;
  for (const ch of text.toLowerCase()) {
    if (vowels.includes(ch)) {
      count++;
    }
  }

  return count;
}

function greet(name) {
  return "Hello, " + name + "!";
}

console.log(countVowels("Hello World")); // expected 3
console.log(greet("Ada"));               // expected "Hello, Ada!"

assert.strictEqual(countVowels("Hello World"), 3);
assert.strictEqual(countVowels("xyz"), 0);
assert.strictEqual(countVowels("AEIOU"), 5);
assert.strictEqual(greet("Ada"), "Hello, Ada!");
console.log("All tests passed");