using Core.Entities;

namespace Core.Discounts
{
    /// <summary>
    /// Factory for creating discount strategy instances based on customer and context.
    /// </summary>
    public interface IDiscountStrategyFactory
    {
        /// <summary>
        /// Gets the appropriate discount strategy for the given customer type and season.
        /// </summary>
        /// <param name="customerType">The type of customer.</param>
        /// <param name="isSeasonal">Whether seasonal discount should be applied.</param>
        /// <returns>The appropriate discount strategy.</returns>
        IDiscountStrategy GetStrategy(CustomerType customerType, bool isSeasonal = false);
    }
}