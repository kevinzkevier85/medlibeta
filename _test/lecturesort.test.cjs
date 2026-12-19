// node _test/lecturesort.test.cjs — lecture cards and filters follow the block's lecture order
"use strict";
const assert = require("assert");
const { lectureSort } = require("../lib/quizcore.js");

const GI = ["L1A", "L1B", "L2", "L3", "L4", "L6", "L8A", "L11", "L15R", "L24B"].map((id) => ({ id }));
let n = 0;
const t = (name, f) => { f(); n++; };

t("block order wins over the alphabet (L1A before L11)", () => {
  assert.deepStrictEqual(lectureSort(["L11", "L24B", "L1A", "L2", "L15R", "L1B"], GI), ["L1A", "L1B", "L2", "L11", "L15R", "L24B"]);
});
t("ids not in the block go last, in number order (L2 before L10)", () => {
  assert.deepStrictEqual(lectureSort(["L10", "L6", "L2X", "L9"], GI), ["L6", "L2X", "L9", "L10"]);
});
t("no lectures list: number order", () => {
  assert.deepStrictEqual(lectureSort(["L11", "L1A", "L02", "L2"], undefined), ["L1A", "L02", "L2", "L11"]);
});
t("input array is not changed", () => {
  const ids = ["L11", "L1A"]; lectureSort(ids, GI);
  assert.deepStrictEqual(ids, ["L11", "L1A"]);
});
console.log(`${n} ผ่าน`);
