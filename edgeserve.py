#!/usr/bin/env python
# coding: utf-8

# # EdgeServe CDN — Simple Simulation
# This notebook is a **simple, beginner-friendly** simulation of how a CDN (Content Delivery Network) works.
# 
# We will build 3 small pieces:
# 1. **Cache** (with LRU + TTL) — stores content temporarily at the edge
# 2. **Origin Server** — the real backend, slower to reach
# 3. **Router** — decides which edge server handles a request (Round Robin)
# 
# Then we simulate a few client requests and check how many were **Cache HIT** vs **Cache MISS**.

# ## Step 1: Import libraries

# In[1]:


import time
import random
from collections import OrderedDict


# ## Step 2: Build the Edge Cache (LRU + TTL)
# 
# - **TTL (Time To Live)** — every cached item expires after a few seconds.
# - **LRU (Least Recently Used)** — if the cache is full, remove the item used longest ago.

# In[2]:


class EdgeCache:
    def __init__(self, capacity, ttl_seconds):
        self.capacity = capacity          # how many items the cache can hold
        self.ttl_seconds = ttl_seconds     # how long an item stays valid
        self.data = OrderedDict()          # stores: key -> (value, expiry_time)
        self.hit_count = 0
        self.miss_count = 0

    def get(self, key):
        """Try to read an item from cache. Returns None if not found/expired."""
        if key not in self.data:
            self.miss_count += 1
            return None

        value, expiry_time = self.data[key]

        if time.time() > expiry_time:
            # item expired (TTL passed) -> remove it, count as miss
            del self.data[key]
            self.miss_count += 1
            return None

        # found and still valid -> mark as recently used, count as hit
        self.data.move_to_end(key)
        self.hit_count += 1
        return value

    def put(self, key, value):
        """Add an item to the cache, removing the oldest used item if full."""
        expiry_time = time.time() + self.ttl_seconds
        self.data[key] = (value, expiry_time)
        self.data.move_to_end(key)

        if len(self.data) > self.capacity:
            oldest_key, _ = self.data.popitem(last=False)  # remove least recently used
            print(f"  (cache full -> removed '{oldest_key}')")

    def hit_ratio(self):
        total = self.hit_count + self.miss_count
        if total == 0:
            return 0
        return round((self.hit_count / total) * 100, 2)


# ## Step 3: Build the Origin Server (the real backend)

# In[3]:


class OriginServer:
    def fetch(self, key):
        """Pretend this is a slow database / backend fetch."""
        time.sleep(0.05)   # small fake delay
        return f"data-for-{key}"


# ## Step 4: Build the Edge Server
# 
# Each edge server has its own cache. When a request comes in:
# 1. Check cache first.
# 2. If found (HIT) → return immediately.
# 3. If not found (MISS) → ask the Origin Server, then save it in cache for next time.

# In[4]:


class EdgeServer:
    def __init__(self, name, cache, origin):
        self.name = name
        self.cache = cache
        self.origin = origin

    def handle_request(self, key):
        result = self.cache.get(key)

        if result is not None:
            print(f"[{self.name}] Cache HIT for '{key}'")
            return result

        print(f"[{self.name}] Cache MISS for '{key}' -> asking origin server")
        result = self.origin.fetch(key)
        self.cache.put(key, result)
        return result


# ## Step 5: Build a simple Router (Round Robin)
# 
# Round Robin means: send request 1 to Server A, request 2 to Server B, request 3 to Server C,
# then back to Server A, and so on — taking turns equally.

# In[5]:


class Router:
    def __init__(self, edge_servers):
        self.edge_servers = edge_servers
        self.next_index = 0

    def get_next_server(self):
        server = self.edge_servers[self.next_index]
        self.next_index = (self.next_index + 1) % len(self.edge_servers)
        return server

    def route_request(self, key):
        server = self.get_next_server()
        return server.handle_request(key)


# ## Step 6: Set up 3 edge servers (Mumbai, Delhi, US)

# In[6]:


origin = OriginServer()

edge_mumbai = EdgeServer("Edge-Mumbai", EdgeCache(capacity=3, ttl_seconds=5), origin)
edge_delhi  = EdgeServer("Edge-Delhi",  EdgeCache(capacity=3, ttl_seconds=5), origin)
edge_us     = EdgeServer("Edge-US",     EdgeCache(capacity=3, ttl_seconds=5), origin)

router = Router([edge_mumbai, edge_delhi, edge_us])

print("3 edge servers created: Mumbai, Delhi, US")


# ## Step 7: Simulate client requests

# In[7]:


# A small pool of content that clients will randomly request
content_keys = ["video1", "image1", "video2", "image2"]

print("Simulating 15 client requests...\n")

for i in range(15):
    key = random.choice(content_keys)
    print(f"Request {i+1}: client wants '{key}'")
    router.route_request(key)
    print()


# ## Step 8: Check cache statistics for each edge server

# In[8]:


for server in [edge_mumbai, edge_delhi, edge_us]:
    print(f"{server.name}: "
          f"hits={server.cache.hit_count}, "
          f"misses={server.cache.miss_count}, "
          f"hit_ratio={server.cache.hit_ratio()}%")


# ## What this notebook shows
# 
# - A **Cache HIT** means the edge server already had the content — fast response, no need to contact origin.
# - A **Cache MISS** means the edge had to ask the Origin Server — slower, but the content gets cached for next time.
# - **Round Robin routing** sends requests to edge servers in turn, regardless of what content is being asked for.
# - Because requests are spread randomly across 3 edges, the *same* content can land on a *different* edge each time — which is why some requests miss even if that content was cached recently on another edge.
# 
# This is a simplified version of how real CDNs like Cloudflare or Akamai reduce load on the origin server and deliver content faster to users.
