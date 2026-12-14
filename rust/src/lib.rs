#![forbid(unsafe_code)]
#[derive(Debug,PartialEq,Eq)]
pub enum Error { State, Range, Fault }
#[derive(Debug,PartialEq,Eq)]
pub enum State { Ready, Active, Fault }
pub struct Device<const N: usize> { state: State, data: [u8;N] }
impl<const N:usize> Default for Device<N> { fn default()->Self { Self::new() } }
impl<const N:usize> Device<N> {
    pub fn new()->Self { Self{state:State::Ready,data:[0;N]} }
    pub fn start(&mut self)->Result<(),Error>{if self.state!=State::Ready{return Err(Error::State)}self.state=State::Active;Ok(())}
    pub fn stop(&mut self)->Result<(),Error>{self.active()?;self.state=State::Ready;Ok(())}
    pub fn fault(&mut self)->Result<(),Error>{self.active()?;self.state=State::Fault;Ok(())}
    pub fn reset(&mut self)->Result<(),Error>{if self.state==State::Active{return Err(Error::State)}*self=Self::new();Ok(())}
    fn active(&self)->Result<(),Error>{match self.state{State::Active=>Ok(()),State::Fault=>Err(Error::Fault),_=>Err(Error::State)}}
    pub fn write(&mut self,offset:usize,data:&[u8])->Result<(),Error>{
        self.active()?;if data.is_empty(){return Err(Error::Range)}
        let end=offset.checked_add(data.len()).ok_or(Error::Range)?;
        self.data.get_mut(offset..end).ok_or(Error::Range)?.copy_from_slice(data);Ok(())
    }
    pub fn read(&self,offset:usize,out:&mut[u8])->Result<(),Error>{
        self.active()?;if out.is_empty(){return Err(Error::Range)}
        let end=offset.checked_add(out.len()).ok_or(Error::Range)?;
        out.copy_from_slice(self.data.get(offset..end).ok_or(Error::Range)?);Ok(())
    }
}
#[cfg(test)]
mod tests {
 use super::*;
 #[test] fn roundtrip(){let mut d=Device::<8>::new();let mut b=[0];assert_eq!(d.read(0,&mut b),Err(Error::State));d.start().unwrap();d.write(7,&[42]).unwrap();d.read(7,&mut b).unwrap();assert_eq!(b,[42]);d.stop().unwrap();}
 #[test] fn bounds(){let mut d=Device::<8>::new();d.start().unwrap();assert_eq!(d.write(usize::MAX,&[1]),Err(Error::Range));assert_eq!(d.write(8,&[1]),Err(Error::Range));assert_eq!(d.write(0,&[]),Err(Error::Range));}
 #[test] fn recovery(){let mut d=Device::<8>::new();d.start().unwrap();d.write(0,&[9]).unwrap();d.fault().unwrap();assert_eq!(d.write(0,&[1]),Err(Error::Fault));d.reset().unwrap();d.start().unwrap();let mut b=[1];d.read(0,&mut b).unwrap();assert_eq!(b,[0]);}
}
