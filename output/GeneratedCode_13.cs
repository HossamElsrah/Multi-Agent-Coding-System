// IOrderService.cs
using System.Threading.Tasks;
using ECommerceCatalog.Models;

namespace ECommerceCatalog.Services
{
    /// <summary>
    /// Interface for order service operations.
    /// </summary>
    public interface IOrderService
    {
        Task<Order> PlaceOrderAsync(string productId);
    }
}