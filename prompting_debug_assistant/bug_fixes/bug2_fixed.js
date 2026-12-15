const assert = require("assert");

function cartTotal(items) {
  let subtotal = 0;
  for (const item of items) {
    subtotal += item.price * item.quantity;
  }

  // Orders of 100 or more get 10% off
  if (subtotal >= 100) {
    return subtotal * 0.9;
  }
  return subtotal;
}

const cart = [
  { name: "keyboard", price: 60, quantity: 1 },
  { name: "mouse", price: 25, quantity: 2 },
];

console.log(cartTotal(cart));

assert.strictEqual(cartTotal(cart), 99);
assert.strictEqual(cartTotal([{ price: 100, quantity: 1 }]), 90);
assert.strictEqual(cartTotal([{ price: 99, quantity: 1 }]), 99);
