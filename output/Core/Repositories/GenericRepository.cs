using System.Collections.Generic;
using System.Linq;
using Core.Entities;
using Core.Interfaces;

namespace Core.Repositories
{
    /// <summary>
    /// In-memory generic repository implementation using dictionary for O(1) lookups.
    /// </summary>
    /// <typeparam name="T">Entity type that must implement <see cref="IEntity"/>.</typeparam>
    public class GenericRepository<T> : IRepository<T> where T : class, IEntity
    {
        private readonly Dictionary<int, T> _entities = new();

        /// <inheritdoc />
        public List<T> GetAll() => _entities.Values.ToList();

        /// <inheritdoc />
        public T? GetById(int id) => _entities.TryGetValue(id, out var entity) ? entity : null;

        /// <inheritdoc />
        public bool Add(T entity)
        {
            if (entity == null) return false;
            _entities[entity.Id] = entity;
            return true;
        }

        /// <inheritdoc />
        public bool Remove(T entity)
        {
            if (entity == null) return false;
            return _entities.Remove(entity.Id);
        }

        /// <inheritdoc />
        public void Update(T entity)
        {
            if (entity != null && _entities.ContainsKey(entity.Id))
            {
                _entities[entity.Id] = entity;
            }
        }
    }
}