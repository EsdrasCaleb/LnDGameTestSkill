import { consumeItem, type Inventory } from "./inventory";

export class PotionAction {
  constructor(
    private readonly inventory: Inventory,
    private health: number,
    private readonly maxHealth: number,
  ) {}

  apply(healAmount: number): number {
    if (!consumeItem(this.inventory, "potion")) return this.health;
    this.health = Math.min(this.maxHealth, this.health + healAmount);
    return this.health;
  }
}
