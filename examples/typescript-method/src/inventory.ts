export type Inventory = { [itemId: string]: number };

export function isAvailable(inventory: Inventory, itemId: string): boolean {
  return (inventory[itemId] ?? 0) > 0;
}

export function consumeItem(inventory: Inventory, itemId: string): boolean {
  if (!isAvailable(inventory, itemId)) return false;
  inventory[itemId] -= 1;
  return true;
}
