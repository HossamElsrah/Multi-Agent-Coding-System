using Core.Entities;

namespace Core.Discounts
{
    /// <summary>
    /// Applies a 10% seasonal discount.
    /// </summary>
    public sealed class SeasonalDiscount : IDiscountStrategy
    {
        /// <inheritdoc />
        public decimal ApplyDiscount(Product product, decimal basePrice) => basePrice * 0.9m;

        /// <inheritdoc />
        public string GetDiscountType() => "Seasonal";
    }
}