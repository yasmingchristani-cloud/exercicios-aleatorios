def eval_loop ():    
    while True: 
        avaliado = input ( "O que você deseja avaliar? " )
        if avaliado == 'none':
            print ('fim')
            break 
        avaliacao = eval (avaliado)
        print ("Resultado:", avaliacao)
    return avaliacao    

imprimir = eval_loop ()       
print  (imprimir)     
            
        
        
