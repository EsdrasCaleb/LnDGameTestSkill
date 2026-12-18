using Example.Game;
using NUnit.Framework;

namespace Example.Tests;

public sealed class DamageFlowTests
{
    [Test]
    public void ReceiveHit_ReducesHealthByArmoredAmount()
    {
        var damage = new DamageService();
        var player = new PlayerController(damage);

        player.ReceiveHit(10, 3);

        Assert.That(damage.Health, Is.EqualTo(93));
    }
}
