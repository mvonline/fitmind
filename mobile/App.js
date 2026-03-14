import React, { useState } from 'react';
import { View, Text, TextInput, TouchableOpacity, ScrollView, StyleSheet, SafeAreaView, KeyboardAvoidingView, Platform } from 'react-native';

const FitMindMobile = () => {
  const [messages, setMessages] = useState([
    { role: 'assistant', agent: 'orchestrator', content: 'Mobile Diagnostic Node online. Patient status?' }
  ]);
  const [input, setInput] = useState('');

  const handleSend = () => {
    if (!input) return;
    setMessages([...messages, { role: 'user', content: input }]);
    setInput('');
    // Mock simulation
    setTimeout(() => {
      setMessages(prev => [...prev, { 
        role: 'assistant', 
        agent: 'alert-agent', 
        content: 'Safety scan: PASSED. Initializing Workout Specialist...' 
      }]);
    }, 1200);
  };

  return (
    <SafeAreaView style={styles.container}>
      {/* Clinical Header */}
      <View style={styles.header}>
        <View style={styles.pulseContainer}>
          <View style={styles.pulseInner} />
        </View>
        <Text style={styles.headerTitle}>FITMIND CLINIC</Text>
        <Text style={styles.headerId}>FM-772-M</Text>
      </View>

      <ScrollView contentContainerStyle={styles.messageScroll}>
        {messages.map((m, i) => (
          <View key={i} style={[styles.messageRow, m.role === 'user' ? styles.userRow : styles.assistantRow]}>
            <View style={[styles.bubble, m.role === 'user' ? styles.userBubble : styles.assistantBubble]}>
              {m.agent && <Text style={styles.agentTag}>{m.agent}</Text>}
              <Text style={styles.messageText}>{m.content}</Text>
            </View>
          </View>
        ))}
      </ScrollView>

      <KeyboardAvoidingView behavior={Platform.OS === 'ios' ? 'padding' : 'height'}>
        <View style={styles.inputArea}>
          <TextInput 
            style={styles.input}
            value={input}
            onChangeText={setInput}
            placeholder="Type your health goal..."
            placeholderTextColor="#94a3b8"
          />
          <TouchableOpacity style={styles.sendButton} onPress={handleSend}>
            <Text style={styles.sendText}>SEND</Text>
          </TouchableOpacity>
        </View>
      </KeyboardAvoidingView>
    </SafeAreaView>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#f8fafc' },
  header: { 
    paddingHorizontal: 20, 
    paddingVertical: 15, 
    borderBottomWidth: 1, 
    borderColor: '#e2e8f0', 
    flexDirection: 'row', 
    alignItems: 'center',
    justifyContent: 'space-between'
  },
  headerTitle: { fontSize: 14, fontWeight: '900', color: '#0d9488', letterSpacing: 2 },
  headerId: { fontSize: 10, color: '#94a3b8', fontFamily: 'monospace' },
  pulseContainer: { width: 10, height: 10, borderRadius: 5, backgroundColor: '#14b8a610', justifyContent: 'center', alignItems: 'center' },
  pulseInner: { width: 6, height: 6, borderRadius: 3, backgroundColor: '#14b8a6' },
  messageScroll: { padding: 20, paddingBottom: 100 },
  messageRow: { marginBottom: 20, flexDirection: 'row' },
  userRow: { justifyContent: 'flex-end' },
  assistantRow: { justifyContent: 'flex-start' },
  bubble: { maxWidth: '85%', padding: 12, borderRadius: 15 },
  userBubble: { backgroundColor: '#0d9488', shadowColor: '#000', shadowOffset: { width: 0, height: 2 }, shadowOpacity: 0.1, shadowRadius: 4, elevation: 3 },
  assistantBubble: { backgroundColor: '#fff', borderWidth: 1, borderColor: '#e2e8f0' },
  messageText: { fontSize: 14, color: '#334155' },
  userBubbleText: { color: '#fff' },
  agentTag: { fontSize: 8, fontWeight: '900', color: '#14b8a6', marginBottom: 4, textTransform: 'uppercase' },
  inputArea: { padding: 15, flexDirection: 'row', backgroundColor: '#fff', borderTopWidth: 1, borderColor: '#e2e8f0' },
  input: { flex: 1, height: 45, backgroundColor: '#f1f5f9', borderRadius: 22, paddingHorizontal: 20, fontSize: 14 },
  sendButton: { marginLeft: 10, backgroundColor: '#0d9488', height: 45, paddingHorizontal: 20, borderRadius: 22, justifyContent: 'center' },
  sendText: { color: '#fff', fontSize: 12, fontWeight: '900' }
});

export default FitMindMobile;
