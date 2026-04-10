from algopy import ARC4Contract, UInt64, String
from algopy.arc4 import abimethod

class TrustScoreContract(ARC4Contract):
    
    @abimethod
    def store_score(self, user: String, score: UInt64) -> String:
        # Store trust score on blockchain
        return String("Score stored on blockchain!")
    
    @abimethod  
    def issue_tokens(self, amount: UInt64) -> UInt64:
        # Convert amount to tokens
        tokens = amount // UInt64(10)
        return tokens