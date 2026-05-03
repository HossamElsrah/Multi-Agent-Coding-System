using Core.Entities;

namespace Core.Interfaces
{
    /// <summary>
    /// Combined repository contract for CRUD operations.
    /// </summary>
    /// <typeparam name="T">Entity type that implements <see cref="IEntity"/>.</typeparam>
    public interface IRepository<T> : IReadRepository<T>, IWriteRepository<T>
        where T : class, IEntity
    {
    }
}