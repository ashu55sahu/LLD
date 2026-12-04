1. *High Level System Design*.

    HLD is the high level architecture or blueprint of software system that define the core components, data flow, communications patterns and scalability without diving into code level.

    - *Core Components :* Services, client,Load     Balancer,   Cache,message Queue,DB.
    - *Data Flow:* strategies how data and requests    flow in data layers like Cache,DB,file systems.
    - *Non Functional goals:* Availability,scalability,security and trade offs

2. *Monolithic Design*

    Monolithic architecture is a style in which app. is created, packed and deployed as a single unified app in one repository and has a single DB.
    All services as tightly couples and run in single process such as auth, payment,notification,user profile
    - Pros :
        1. Easy to start developing and test end to end locally without network hops 
        2.  Faster communication via in memory function instead of slower APIs
        3. easy to deploy and monitor
    - Cons :
        1. SPOF: Single point of failure.Whole system
            will be down due to a minor crash in any feature.
        2. Scaling : if only one module need Higher configuration then need to scale whole app
        3. Hard to develop: as the team and app     grows it will cause merge conflicts and delayed release due to common repository
    - When to Use:
        1. Small Applications or MVPs.
        2. When the product requirements are still evolving
        3.Small developers team.

3. Microservice Architecture

    Its a type of distributed System in which application is break into small independent services like auth ,payment,product,notification etc which can de developed, deployed and scaled independently and communicating over a network.
    ## Core Characteristics:
        a. First point Independent Deployment
        b. Decentralize Data-DB per service
        c. Communication :
            Synchronous (REST / gRPC) and	Asynchronous (Queues / Kafka)
    ## Supporting Components:
        a. *API Gateway*
            For any external client(web/mob) it is the Single Entry Point which routes request to the internal micro services, it handles auth ,rate limiting and SSL.
    
4. Latency
    Latency is the time taken between a request and response.
    *Small parts sums up to cause Latency as*:
        1. Network delays: time taken by data packets traveling in fiber optics or wifi or mobile network between yourn device and server
        2. Computational  time: time taken to run the code and do computations
        3. Database lookups.
    *How to reduce Latency :*
        1. Caching(Redis or Memcached)
        2. CDN
        3. DB Indexing and read replicas.
5. Throughput:
    Throughput is the Volume of task a system can handle per second (Megabits/sec or request/sec)
    *COmmon Metrics:*
        1. RPS or QPS: how many http request or DB queries a system handles/ sec.
        2. TPS(Transactions/sec):, how many complete transaction (upi payment or order checkout) a system completes/sec
        3. Data flow(mbps or gbps): how much raw data flows through the system network,disk or streaming pipeline per second
    *how to improve Throughput*:
        Remove Bottleneck on 3 main layers:
        1. Compute or Server layer:
            a. Horizontal scaling with Load Balancer.
            b. Asynchronous /Non blocking I/O.
        2. Data pr Storage layer:
            a. sharding(Partitioning)
            b. Connection Pool
            c. Read Replicas of db.
            d. In-Memory Caching-Redis/Memcached, read from RAM
        3. Network/Architecture layer:
            a. Kafka/Queue
            b. CDN
            c. Compact Serialization or Compression, use binary format

    *Where Your System Is Slowing Down Best Fix to Boost Throughput*
        1.CPU is maxed out at 100%	:Add more servers (Horizontal Scaling) behind a Load Balancer.
        2. Database reads are overloaded : Add Redis Cache and Read Replicas.
        3. Database writes are overloaded :	Use Batching, Sharding, or buffer writes via Kafka.
        4. Threads are stuck waiting on slow tasks : Move slow tasks to Message Queues and use Async I/O.
    
6. Availability
    Availability is the operational uptime of a system or website or application ,it is proportional to its Fault Tolerance. Example : Collage website on result day or high traffic form filling.
    Monolith system : SPOF(Single point of failure)
    *How Systems Achieve High Availability*
        1. Distributed system
        2. Redundancy - Make copies of server and db
        3. Replication: redundancy + synchronization
        4. Load Balancer
        5. Multi Region Deployment: Keeping backup db in multiple cities
7. Consistency
    when multiple user requesting info from application and all are getting same info then system is consistent but if some user getting different result due to some recent modifications and all the system are not synced then its inconsistent system and this reading is called as Dirty Read.
    Example :Ticket booking having decentralized servers in different regions or Bank deposits should reflect instantly in balance.
    Monolithic System: high Consistency
    Distributed System: requires to implement strategies
    *Factors Improving Consistency*
    1. Increase network bandwidth
    2. Decrease distance between replicas
    3. Stop the read while all system updates.

8. CAP Theorem
    C: Consistency , A :Availability, P: Partition tolerant
    Partition means in D.S when a server is down or lost, means network is partitioned.
    CAP Theorem states that among 3 properties only 2 can we achieved for a system and 3rd will be compromised.
    Bank Services                 : C + P , A compromised
    Social media Post             : A + P , C compromised
    Centralized/Monolithic system : C + A , P compromised

9. *Vertical Scaling*
    
    Increase the hardware of single server like RAM ,Hard Disk, Processor etc.
    
    *Pros* : Easy implementation, less power, easy management
    
    *Cons* : SPOF, Expensive(Quality components),Limit on hardware.

10. *Horizontal Scaling*

    - Adding more independent servers to share the workload behind a Load Balancer.

    - *App/Web Server(Code)* : is duplicated with identical clones
    - *DB server* : divided via Sharding(split writes) or read replicas.
    - *Cache servers* (like Redis or Memcached) are usually divided (sharded/partitioned) across multiple nodes using Consistent Hashing so each server stores a unique slice of keys in RAM