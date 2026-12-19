function countVowels(text) {
  const vowels = ["a", "e", "i", "o", "u"];
  let count = 0;

  for (const ch of text.toLowerCase() {
    if (vowels.includes(ch)) {
      count++;
    }
  }

  return count;
}

function greet(name) {
  return "Hello, " + name + "!"
}

console.log(countVowels("Hello World")); // expected 3
console.log(greet("Ada");                // expected "Hello, Ada!"
