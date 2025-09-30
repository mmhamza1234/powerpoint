import React, { useState } from 'react';
import { Box, Button, FormControl, FormLabel, Input, Stack, Text, Link, useToast } from '@chakra-ui/react';
import axios from 'axios';

const API_BASE = '/api';

interface JobStatus {
  id: string;
  source_url: string;
  status: string;
  file_path?: string;
}

const JobList: React.FC = () => {
  const [jobId, setJobId] = useState('');
  const [jobStatus, setJobStatus] = useState<JobStatus | null>(null);
  const toast = useToast();

  const fetchStatus = async () => {
    if (!jobId) return;
    try {
      const response = await axios.get(`${API_BASE}/presentations/${jobId}/status`);
      setJobStatus(response.data);
    } catch (error: any) {
      toast({ title: 'Error fetching status', description: error.message, status: 'error', duration: 4000 });
    }
  };

  return (
    <Box borderWidth="1px" borderRadius="md" p={4}>
      <Stack spacing={4}>
        <FormControl>
          <FormLabel>Presentation ID</FormLabel>
          <Input value={jobId} onChange={(e) => setJobId(e.target.value)} placeholder="UUID" />
        </FormControl>
        <Button onClick={fetchStatus} colorScheme="green">Check Status</Button>
        {jobStatus && (
          <Box>
            <Text><strong>ID:</strong> {jobStatus.id}</Text>
            <Text><strong>Source:</strong> {jobStatus.source_url}</Text>
            <Text><strong>Status:</strong> {jobStatus.status}</Text>
            {jobStatus.status === 'completed' && (
              <Link href={`${API_BASE}/presentations/${jobStatus.id}/download`} color="blue.500" isExternal>
                Download PPTX
              </Link>
            )}
          </Box>
        )}
      </Stack>
    </Box>
  );
};

export default JobList;