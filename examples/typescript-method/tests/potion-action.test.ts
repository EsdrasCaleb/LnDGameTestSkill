import { describe, expect, it } from "vitest";
import { PotionAction } from "../src/potion-action";

describe("PotionAction", () => {
  it("consumes a potion and caps healing at maximum health", () => {
    const inventory = { potion: 1 };
    const action = new PotionAction(inventory, 90, 100);

    expect(action.apply(30)).toBe(100);
    expect(inventory.potion).toBe(0);
  });
});
