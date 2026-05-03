namespace Core.Entities
{
    /// <summary>
    /// Specifies the type of customer for discount calculation purposes.
    /// </summary>
    public enum CustomerType
    {
        /// <summary>
        /// Regular customer with no special discounts.
        /// </summary>
        Regular,

        /// <summary>
        /// VIP customer eligible for VIP discounts.
        /// </summary>
        VIP
    }
}