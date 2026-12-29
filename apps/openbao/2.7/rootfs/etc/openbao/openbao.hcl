# Default configuration: integrated storage, plain HTTP inside the cluster (TLS at the Route, or mount your own file here).
ui = true

storage "raft" {
  path = "/openbao/data"
}

listener "tcp" {
  address         = "0.0.0.0:8200"
  cluster_address = "0.0.0.0:8201"
  tls_disable     = true
}
