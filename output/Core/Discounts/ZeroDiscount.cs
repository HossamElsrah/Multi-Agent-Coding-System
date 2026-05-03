using Core.Entities;

namespace Core.Discounts
{
    /// <summary>
    /// No discount applied - the base price is returned unchanged.
    /// </summary>
    public sealed class ZeroDiscount : IDiscountStrategy
    {
        /// <inheritdoc />
        public decimal ApplyDiscount(Product product, decimal basePrice) => basePrice;

        /// <inheritdoc />
        public string GetDiscountType() => "None";
    }
}