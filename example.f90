module example_mod
  implicit none

contains

  subroutine square_array(x, y, n)
    integer, intent(in) :: n
    real(8), intent(in)  :: x(n)
    real(8), intent(out) :: y(n)
    integer :: i

    do i = 1, n
      y(i) = x(i) ** 2
    end do

  end subroutine square_array

end module example_mod
