import React, { useState } from 'react';
import { Box, Button, FormControl, FormLabel, Input, Textarea, VStack, useToast } from '@chakra-ui/react';
import axios from 'axios';

const API_BASE = '/api';

const JobForm: React.FC = () => {
  const [urls, setUrls] = useState('');
  const toast = useToast();

  const submitJobs = async () => {
    const lines = urls.split(/\r?\n/).filter(Boolean);
    if (lines.length === 0) return;
    try {
      const payload = lines.map((url) => ({ source_url: url }));
      const response = await axios.post(`${API_BASE}/presentations/batch`, payload);
      toast({ title: 'Jobs created', status: 'success', duration: 3000 });
      setUrls('');
    } catch (error: any) {
      toast({ title: 'Error creating jobs', description: error.message, status: 'error', duration: 5000 });
    }
  };

  return (
    <Box borderWidth="1px" borderRadius="md" p={4}>
      <VStack spacing={4} align="stretch">
        <FormControl>
          <FormLabel>GenSpark URLs (one per line)</FormLabel>
          <Textarea value={urls} onChange={(e) => setUrls(e.target.value)} placeholder="https://example.gensparkspace.com/" />
        </FormControl>
        <Button colorScheme="blue" onClick={submitJobs}>Submit</Button>
      </VStack>
    </Box>
  );
};

export default JobForm;