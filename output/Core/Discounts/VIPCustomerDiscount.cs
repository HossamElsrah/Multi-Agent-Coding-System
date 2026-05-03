using Core.Entities;

namespace Core.Discounts
{
    /// <summary>
    /// Applies a 15% VIP customer discount.
    /// </summary>
    public sealed class VIPCustomerDiscount : IDiscountStrategy
    {
        /// <inheritdoc />
        public decimal ApplyDiscount(Product product, decimal basePrice) => basePrice * 0.85m;

        /// <inheritdoc />
        public string GetDiscountType() => "VIP";
    }
}