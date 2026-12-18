using System;

namespace Example.Game;

public sealed class DamageService
{
    public int Health { get; private set; } = 100;

    public void ApplyDamage(int amount, int armor)
    {
        var damage = ArmorCalculator.ReduceDamage(amount, armor);
        Health -= damage;
    }
}

public static class ArmorCalculator
{
    public static int ReduceDamage(int amount, int armor)
    {
        return Math.Max(0, amount - armor);
    }
}

public sealed class PlayerController
{
    private readonly DamageService _damage;

    public PlayerController(DamageService damage) => _damage = damage;

    public void ReceiveHit(int amount, int armor)
    {
        _damage.ApplyDamage(amount, armor);
    }
}
