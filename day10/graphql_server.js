const { ApolloServer, gql } = require('apollo-server');

// Định nghĩa schema (GraphQL type)
const typeDefs = gql`
  type Call {
    id: ID!
    caller: String!
    callee: String!
    codec: String
    duration: Int
    cost: Float
  }

  type Query {
    calls: [Call!]!
    call(id: ID!): Call
  }
`;

// Dữ liệu giả lập
const calls = [
  { id: '1', caller: '0987...', callee: '0123...', codec: 'G.729', duration: 300, cost: 2500 },
  { id: '2', caller: '0903...', callee: '0912...', codec: 'OPUS', duration: 600, cost: 6000 },
];

// Resolver (xử lý query)
const resolvers = {
  Query: {
    calls: () => calls,
    call: (_, { id }) => calls.find(c => c.id === id),
  },
};

const server = new ApolloServer({ typeDefs, resolvers });

server.listen({ port: 4000 }).then(({ url }) => {
  console.log(`🚀 GraphQL server ready at ${url}`);
});
