import React from 'react';
import { Box, Container, Heading } from '@chakra-ui/react';
import JobForm from './components/JobForm';
import JobList from './components/JobList';

const App: React.FC = () => {
  return (
    <Container maxW="container.lg" py={8}>
      <Heading as="h1" mb={6}>GenSpark PPT Generator</Heading>
      <JobForm />
      <Box mt={10}>
        <JobList />
      </Box>
    </Container>
  );
};

export default App;