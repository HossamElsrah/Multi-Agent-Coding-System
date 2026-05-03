using Core.Entities;

namespace Core.Discounts
{
    /// <summary>
    /// Strategy interface for applying discounts to products.
    /// </summary>
    public interface IDiscountStrategy
    {
        /// <summary>
        /// Applies the discount to the base price using this strategy.
        /// </summary>
        /// <param name="product">The product being purchased.</param>
        /// <param name="basePrice">The base price before discount.</param>
        /// <returns>The discounted price.</returns>
        decimal ApplyDiscount(Product product, decimal basePrice);

        /// <summary>
        /// Gets the type of discount this strategy represents.
        /// </summary>
        /// <returns>A string describing the discount type.</returns>
        string GetDiscountType();
    }
}